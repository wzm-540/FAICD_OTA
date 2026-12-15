from pathlib import Path
import os,sys,subprocess,re,shutil
root=Path(__file__).resolve().parents[1]
os.chdir(root)
os.environ['TMPDIR']=str(root/'tmp')
def read(path):
 out={};active=False
 for line in Path(path).open():
  if line.strip()=='VALUE':active=True;continue
  if not active:continue
  m=re.match(r'"([^"]+)"\s+(.+)',line)
  if not m:continue
  k,v=m.groups();v=re.sub(r'^"[^"]+"\s+','',v).removesuffix(' PROP(').strip()
  try:v=complex(*map(float,v.strip('() ').split())) if v.startswith('(') else float(v)
  except (ValueError,TypeError):continue
  out.setdefault(k,[]).append(v)
 return out
cases={'DC_AC':'ac ac start=1 stop=10G dec=100','STB':'stb stb probe=IPRB0 start=1 stop=10G dec=100','SR':'tran tran stop=900n maxstep=100p','Noise':'noise (VOUT 0) noise iprobe=VDIFF start=1 stop=10G dec=100','Transient':'tran tran stop=40m maxstep=10u'}
fields='ids gm gds vgs vds vdsat vth region'.split()
def run(folder,k,p):
 d=folder/k;d.mkdir(parents=True)
 body=Path('netlists/FB_'+k+'/spectre/schematic/netlist/netlist').read_text()
 inp='simulator lang=spectre\nglobal 0\nparameters '+' '.join(p.split())+'\ninclude "/ALL_PDK/gpdk045_v_6_0/models/spectre/gpdk045.scs" section=tt\n'+body+'\nopts options temp=27 reltol=1e-6 vabstol=1e-8 iabstol=1e-14\nsaveOptions options save=allpub\nsave VSUP:p\n'
 if k=='DC_AC':inp+=''.join('save '+' '.join('IOTA.IC.M%d:%s'%(j,f) for f in fields)+'\n' for j in range(1,12))
 if k=="DC_AC":inp+="".join("save "+" ".join("IOTA.IB."+m+":"+f for f in fields)+"\n" for m in "Mb1 MNA MNB MYp MXp MPBc MPB MPC MXn MYn".split())
 inp+='op dc\n'+cases[k]+'\n'
 (d/'input.scs').write_text(inp)
 with (d/'stdout').open('w') as out:
  subprocess.run(['/eda/cadence/SPECTRE251/tools/bin/spectre','input.scs','-format','psfascii','-raw','psf','+log','spectre.log'],cwd=d,stdout=out,stderr=subprocess.STDOUT,check=True)
 print(k,'OK',flush=True)
if __name__=='__main__':
 folder=Path('results')/sys.argv[1];folder.mkdir()
 shutil.copy(sys.argv[2],folder/'params.txt')
 for k in sys.argv[3:] or cases:run(folder,k,(folder/'params.txt').read_text())
