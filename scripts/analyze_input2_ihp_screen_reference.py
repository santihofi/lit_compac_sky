#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Santiago Hofwimmer
# SPDX-License-Identifier: Apache-2.0 WITH SHL-2.1
"""Match IHP receiver-loaded captures to the bare reference at each PVT point."""
import argparse
import itertools
import json
from pathlib import Path
import numpy as np
import pandas as pd
import yaml
from check_chipify_results import audit
from check_core_ac_capture import check_curve

root = Path(__file__).resolve().parents[1]
ev = root / "doc/porting/evidence"
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--full", action="store_true")
args = parser.parse_args()
stem = "input2_ihp_pvt_reference" if args.full else "input2_ihp_screen_reference"
project = root / "verification/porting" / ("ihp_input2_pvt_reference" if args.full else "ihp_input2_screen_reference")
cols = ["corner_mos", "temp", "vdd"]
bare = pd.read_csv(ev / "ihp_calibrated_pvt.csv").set_index(cols)
nominal = pd.read_csv(ev / "ihp_input2_quiet_corners.csv").set_index("corner_mos")
points = pd.read_csv(ev / "sky_input2_pair_global_codes.csv")[cols].drop_duplicates()
records, waves = [], {}
for sheet in sorted((project / "datasheets/points").glob("*.yaml")):
    out = project / "out" / sheet.stem
    audit(sheet, out, False)
    frame = pd.read_csv(out / "simulation_results.csv", dtype={"run_id": str})
    params = yaml.safe_load(sheet.read_text())["parameters"]
    expected = list(itertools.product(*[[0] if v == "range(1)" else v for v in params.values()]))
    assert len(frame) == len(expected) and set(map(tuple, frame[list(params)].values)) == set(expected)
    for _, row in frame.iterrows():
        original = bare.loc[(row.corner_mos, row.temp, row.vdd)]
        assert original.gcode == row.gcode and original.ibias == row.ibias
        meta = json.loads((out / "simulation_results.meta.json").read_text())
        directory = Path(meta["analysis_dirs"]["ac"])
        wave = pd.read_csv(out / directory / f"run_{row.run_id}__ac.csv")
        waves[f"{sheet.stem}_{row.run_id}" if args.full else sheet.stem] = wave.to_numpy()
        waves["columns"] = wave.columns.to_numpy(dtype=str)
        sky = {"fs": "sf", "sf": "fs"}.get(row.corner_mos, row.corner_mos)
        record = dict(corner_mos=sky, matched_corner=row.corner_mos, temp=row.temp, vdd=row.vdd, ihp_gcode=row.gcode)
        for n in [1, 2]:
            bw, gain = f"bw_in{n}_mhz", f"acgain_in{n}"
            check_curve(wave, f"ac{n}.gd", row[gain], row[bw])
            if row.temp == 27 and row.vdd == 1.5:
                for metric in [bw, gain]:
                    assert np.isclose(row[metric], nominal.loc[row.corner_mos, metric], rtol=1e-5), (sheet, metric)
            record[f"ihp_{bw}"] = row[bw]
            record[f"ihp_{bw}_bare"] = original[bw]
        records.append(record)
refs = pd.DataFrame(records)
if args.full:
    points = bare.reset_index()[cols]
    controls = refs.merge(pd.read_csv(ev / "input2_ihp_screen_reference.csv"), on=cols, validate="one_to_one", suffixes=("", "_prior"))
    assert len(controls) == 10
    for key in refs.columns.difference(cols):
        if key == "matched_corner":
            assert controls[key].equals(controls[key + "_prior"])
        else:
            assert np.allclose(controls[key], controls[key + "_prior"], rtol=1e-5), key
assert len(refs) == (45 if args.full else 10) and set(map(tuple, refs[cols].values)) == set(map(tuple, points.values))
refs.to_csv(ev / f"{stem}.csv", index=False)
np.savez_compressed(ev / f"{stem}_waveforms.npz", **waves)
print(refs.to_string(index=False))
