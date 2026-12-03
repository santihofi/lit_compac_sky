# SKY130 geometry and model coverage

Checked in IIC-OSIC-TOOLS 2026.10 on 2026-10-29.
A layout generator's minimum width and length do not establish the simulator model's supported geometry range.

## Low-threshold PMOS has a different minimum length

The installed TT model bins start at L=0.35 um for pfet_01v8_lvt.
The standard pfet_01v8, nfet_01v8 and nfet_01v8_lvt bins start at 0.15 um.
The KLayout cells/fet.py also clamps the low-threshold PMOS length to 0.35 um.
A 0.15 um low-threshold PMOS is therefore not a supported speed or headroom experiment with these models and PCells.

Run python3 scripts/probe_sky_model_lengths.py after selecting sky130A to record the limits and model-file hashes.
These minima are bounds across all bins, so a specific width and length must still lie inside the same valid bin.
Replacing a low-threshold device with a standard device to obtain a shorter length requires new gate-voltage, current and corner checks.

## Native NMOS has discrete model bins

The installed `sky130_fd_pr__nfet_03v3_nvt.pm3.spice` defines nine narrow geometry bins.
The centers below are in micrometres, and each bound extends 0.005 um from its center.

| Finger width | Supported lengths |
| ---: | --- |
| 10.0 | 0.5 |
| 4.0 | 0.5 |
| 1.0 | 0.5, 0.6 |
| 0.7 | 0.5, 0.6 |
| 0.42 | 0.5, 0.6, 0.8 |

A probe using 5 um fingers failed with `could not find a valid modelname` even though the length exceeded the layout generator's minimum.
Using 4 um fingers at L=0.5 um ran successfully.
Check the installed model before any geometry sweep, because a mathematically interpolated size can fall outside every model bin.

The Xschem total width is `W = nf × finger_width`.
For sixteen 4 um fingers, write W=64, nf=16 and L=0.5.
The KLayout PCell's `w` is the finger width, so the corresponding PCell parameters use w=4, nf=16 and l=0.5.

## Keep the parasitic geometry in step

The stock Xschem MOS symbols derive drain/source diffusion area and perimeter from the integer number of diffusion regions.
For odd finger counts, use the same integer expressions as the symbol, rather than nf/2.
The displayed width alone does not update handwritten ad/as/pd/ps values.
The symbols also use nrd=nrs=0.29/W.
Recompute those values when a handwritten sizing deck changes W.

## Select a device through the PCell type

The `skywater130` KLayout library exposes `nfet` and `pfet` PCells with a `type` parameter.
Low-threshold devices are supported choices, including `sky130_fd_pr__nfet_01v8_lvt` and `sky130_fd_pr__pfet_01v8_lvt`.
The native `sky130_fd_pr__nfet_03v3_nvt` is another nfet type.
There is no separately named low-threshold PCell to look up.
The library's `bulk` choice controls a tie or guard ring, not an automatic isolated source-tied well.

These checks establish model coverage and generator interfaces.
Each generated device still requires DRC, extraction and LVS before use in a verified macro.

## Check the extracted length of high-poly resistors

In the installed skywater130 res_poly PCell, a len request of 3.59 um on sky130_fd_pr__res_high_po_1p41 produces a 3.71 um resistor marker on 66/13.
Magic extracts 3.71 um in the resistor subcircuit.
For the tested 1.41 and 2.85 um families, subtract 0.12 um from the intended grid-rounded electrical length when setting len.
For example, len 1.62 um gives an extracted length of 1.74 um on the 2.85 um family.
Check the serialized marker and the extracted subcircuit after a PDK update.
An isolated coupon can pass DRC at either length.
