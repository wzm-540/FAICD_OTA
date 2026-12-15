# FAICD OTA

Ziming Wang (zw5112) and Zhongbo Liu (zl6386) · ECE-GY 6403 · Fall 2026

[Final report (PDF)](submission/FAICD_OTA_Report.pdf) · [Editable report (Word)](submission/FAICD_OTA_Report.docx)

The final single-ended, NMOS-input folded-cascode OTA uses the gpdk045 process. The circuit includes four bias branches and a 10 µA reference. The load is a single 2 pF capacitor in each testbench.

## Open the design

From the repository root on the course server, run the following in a graphical terminal.

```bash
cd initial
./open.sh &
```

In Library Manager, open FAIC_Initial → OTA_Final → schematic. The top level connects OTA_Core and OTA_Bias. FB_DC_AC, FB_STB, FB_SR, FB_Noise and FB_Transient use this design. The TB_* cells retain the ideal-bias experiments.

## Reproduce the report

Use the course environment with Virtuoso IC25.1, Spectre 25.1, gpdk045 v6.0 and Python 3.9 or later. From initial, run

```bash
bash scripts/reproduce.sh balanced
```

The script generates Spectre netlists from the five FB_* schematics, runs the analyses and writes PSF data, logs and CSVs to a timestamped directory under results. Run `bash scripts/reproduce.sh real` for the original core with the bias network. The initial ideal-bias version uses scripts/cad netlist, scripts/run.py and params/pdf.txt.

Use params/balanced.txt for the final design. W is the width per finger. Finger counts are set in the schematic. The final VCM is 0.76 V. Vlo and Vhi independently set the pulse levels for the slew test. No saved ADE session is required.

| TT, 27 °C, VDD = 1.2 V | Result |
|---|---|
| Open-loop gain / bandwidth | 60.150 dB / 85.76 kHz |
| Unity-feedback phase margin | 62.17° |
| Slew rate, 20–80% | +31.16 / −35.49 V/µs |
| Total supply power | 268.38 µW |
| Input noise, 1 Hz–1 MHz | 16.07 µV rms |
| 100 Hz transient gain | 60.135 dB |

Results are nominal. Process corners and mismatch remain unverified. Coordinate binary OA edits and close the cellview before committing. Generated simulation directories, local notes, PDK files and credentials are excluded.
