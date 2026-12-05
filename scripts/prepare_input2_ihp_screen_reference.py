#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Santiago Hofwimmer
# SPDX-License-Identifier: Apache-2.0 WITH SHL-2.1
"""Generate receiver-loaded IHP references at the ten smaller-pair screen points."""
import argparse
from pathlib import Path
import pandas as pd
import yaml

root = Path(__file__).resolve().parents[1]
base = root / "verification/porting"
source = base / "ihp_input2_quiet_reference"
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--full", action="store_true")
args = parser.parse_args()
target = base / ("ihp_input2_pvt_reference" if args.full else "ihp_input2_screen_reference")
ev = root / "doc/porting/evidence"
bare = pd.read_csv(ev / "ihp_calibrated_pvt.csv").set_index(["corner_mos", "temp", "vdd"])
points = pd.read_csv(ev / "sky_input2_pair_global_codes.csv")[["corner_mos", "temp", "vdd"]].drop_duplicates()
(target / "tb").mkdir(parents=True, exist_ok=True)
(target / "datasheets/points").mkdir(parents=True, exist_ok=True)
deck = (source / "tb/ac.spice").read_text()
assert deck.count("VOL=' 1.5*(1-") == 5
(target / "tb/ac.spice").write_text(deck.replace("VOL=' 1.5*(1-", "VOL=' v(vdd)*(1-"))
(target / "settings.json").write_bytes((source / "settings.json").read_bytes())
header = "# SPDX-FileCopyrightText: 2026 Santiago Hofwimmer\n# SPDX-License-Identifier: Apache-2.0 WITH SHL-2.1\n"
if args.full:
    points = bare.reset_index()[["corner_mos", "temp", "vdd"]]
    points = points[(points.temp == 27) & (points.vdd == 1.5)]
for sky, temp, vdd in points.itertuples(index=False, name=None):
    corner = {"sf": "fs", "fs": "sf"}.get(sky, sky)
    ref = bare.loc[(corner, temp, vdd)]
    assert ref.gate_tracks_vdd == 1
    sheet = yaml.safe_load((source / f"datasheets/nominal/quiet_reference_{corner}.yaml").read_text())
    sheet["parameters"].update(temp=[temp], vdd=[vdd], gcode=[int(ref.gcode)], ibias=[ref.ibias])
    path = target / f"datasheets/points/{corner}_{temp}C_{round(vdd*1000)}mV.yaml"
    if args.full:
        group = bare.loc[corner]
        assert group.gcode.nunique() == group.ibias.nunique() == 1 and group.gate_tracks_vdd.eq(1).all()
        sheet["parameters"].update(temp=sorted(map(int, group.index.unique("temp"))),
                                   vdd=sorted(map(float, group.index.unique("vdd"))))
        path = target / f"datasheets/points/{corner}.yaml"
    path.write_text(header + yaml.safe_dump(sheet, sort_keys=False))
