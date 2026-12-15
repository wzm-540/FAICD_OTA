from run import *
import math,csv,cmath
base=Path('results')/sys.argv[1]
def get(case,file):
 return read(base/case/'psf'/file)
def write(name,h,rows):
 with (base/(name+'.csv')).open('w') as f:
  w=csv.writer(f);w.writerow(h.split());w.writerows(rows)
def db(v):return 20*math.log10(abs(v))
def phase(v):return math.degrees(cmath.phase(v))
def crosses(x,y,a,log=False):
 for i in range(1,len(x)):
  if (y[i-1]<a)!=(y[i]<a):
   u=(a-y[i-1])/(y[i]-y[i-1])
   yield x[i-1]*(x[i]/x[i-1])**u if log else x[i-1]+u*(x[i]-x[i-1])
o=get('DC_AC','op.dc')
rows=[]
for i in range(1,12):
 v=[o['IOTA.IC.M%d:%s'%(i,k)][0] for k in fields]
 rows.append(['M'+str(i)]+v+[abs(v[4])-abs(v[5])])
write('device_op','MOS '+' '.join(fields)+' margin_V',rows)
write('nodes','node V',[(n,v[0]) for n,v in o.items() if ':' not in n and '.n1' not in n])
print('region', [int(r[-2]) for r in rows], 'min margin V',min(r[-1] for r in rows))
print('VOUT',o['VOUT'][0],'total uW',-o['VDD'][0]*o['VSUP:p'][0]*1e6)
a=get('DC_AC','ac.ac')
h=[v/(p-n) for v,p,n in zip(a['VOUT'],a['VINP'],a['VINN'])]
for k,x,v in [('ac',a['freq'],h),('stb',(b:=get('STB','stb.stb'))['freq'],b['loopGain'])]:
 y=list(map(db,v))
 write(k,'Hz dB phase_deg',zip(x,y,map(phase,v)))
 print(k,'dB',y[0],'phase',phase(v[0]),'0dB Hz',list(crosses(x,y,0,True)))
 if k=='ac':print('f3 Hz',list(crosses(x,y,y[0]-3,True)))
print(get('STB','stb.margin.stb'))
n=get('Noise','noise.noise')
write('noise','Hz input_V_rtHz output_V_rtHz',zip(n['freq'],n['in'],n['out']))
print('noise V/rtHz',[(n['freq'][i],n['in'][i]) for i in (300,600)])
for k in ['SR','Transient']:
 s=get(k,'tran.tran.tran');t=s['time'];y=s['VOUT'];u=s['VINP'] if k=='SR' else [p-q for p,q in zip(s['VINP'],s['VINN'])]
 write(k.lower(),'s '+('VINP' if k=='SR' else 'Vdiff')+' VOUT',zip(t,u,y))
 if k=='SR':
  lo=y[0];hi=y[next(i for i,x in enumerate(t) if x>=490e-9)]
  print('step',lo,hi,y[-1])
  times=[list(crosses(t,y,lo+(hi-lo)*z)) for z in [.2,.4,.6,.8]]
  for j in (0,1):
   z=[next(q for q in ts if (100e-9<q<500e-9 if j==0 else q>500e-9)) for ts in times]
   print('20-80 V/us',.6*(hi-lo)/(z[-1]-z[0])*1e-6,'segments',[(hi-lo)*.2/(r-l)*1e-6 for l,r in zip(z,z[1:])])
 else:
  def pp(v):return max(v)-min(v)
  print('tran dB',db(pp(y[len(y)//2:])/pp(u[len(u)//2:])))
# Integrate the differential input noise PSD over the report band.
f=n['freq']; en=n['in']
end=min(range(len(f)),key=lambda j:abs(f[j]-1e6))
assert math.isclose(f[end],1e6) and math.isclose(f[0],1.)
print('Input noise 1 Hz to 1 MHz (uV rms)',1e6*math.sqrt(sum((f[j]-f[j-1])*(en[j]**2+en[j-1]**2)/2 for j in range(1,end+1))))
