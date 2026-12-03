#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Santiago Hofwimmer
# SPDX-License-Identifier: Apache-2.0 WITH SHL-2.1
"""Check all DC-feasible settings of the globally fixed smaller pair."""
import copy
import json
from pathlib import Path
import pandas as pd
import yaml

ROOT = Path(__file__).resolve().parents[1]
base = ROOT / "verification/porting"
source = base / "sky_input2_pair_width"
target = base / "sky_input2_pair_global_ac"
evidence = ROOT / "doc/porting/evidence"
frames = [pd.read_csv(evidence / f"sky_input2_pair_{name}.csv") for name in ["global_codes", "bias"]]
data = pd.concat(frames, ignore_index=True).drop_duplicates(
    ["corner_mos", "temp", "vdd", "bias_factor", "gcode"], keep="first")
feasible = data[data.dc_screen_pass]
assert len(feasible) > 0
assert feasible.rtrim_scale.eq(1.7).all()
assert (source / "tb/replica.spice").read_text() == (base / "sky_input2_pair_global_codes/tb/replica.spice").read_text()
(target / "tb").mkdir(parents=True, exist_ok=True)
(target / "datasheets/points").mkdir(parents=True, exist_ok=True)
for name in ["replica", "ac", "fanout"]:
    (target / f"tb/{name}.spice").write_text((source / f"tb/{name}.spice").read_text())
template = yaml.safe_load((source / "datasheets/pair_ss.yaml").read_text())
header = "# SPDX-FileCopyrightText: 2026 Santiago Hofwimmer\n# SPDX-License-Identifier: Apache-2.0 WITH SHL-2.1\n"
for (corner, temp, vdd, factor), group in feasible.groupby(["corner_mos", "temp", "vdd", "bias_factor"]):
    sheet = copy.deepcopy(template)
    params = yaml.safe_load((base / "sky_input2_pair_global_codes" /
        f"datasheets/codes/range_{corner}_{temp}C_{round(vdd*1000)}mV.yaml").read_text())["parameters"]
    params.update(gcode=sorted(map(int, group.gcode)), bias_factor=[float(factor)])
    sheet["parameters"] = params
    sheet["tests"]["replica"]["tail_gate_v"]["max"] = float(vdd)
    name = f"{corner}_{temp}C_{round(vdd*1000)}mV_bias_{factor}".replace(".", "p") + ".yaml"
    (target / "datasheets/points" / name).write_text(header + yaml.safe_dump(sheet, sort_keys=False))
(target / "settings.json").write_text(json.dumps({"num_cores": 4, "sim_timeout_sec": 600}) + "\n")
(target / "README.md").write_text("""# Smaller-pair trim-factor-1.7 AC

Replay DC and test bare and identical-receiver loads at every observed DC-feasible code/current setting.
Driver and receiver share the same smaller-pair geometry and trim factor 1.7.
The receiver uses input 1, with 25 fF wire per driver output.
This comparison does not inherit AC or loop results from trim factor 1.4.
""")
print(f"Prepared {len(feasible)} settings")
