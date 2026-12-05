#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Santiago Hofwimmer
# SPDX-License-Identifier: Apache-2.0 WITH SHL-2.1
"""Replay the three-group vector calibration in scalar DC and both AC benches."""
from pathlib import Path
import pandas as pd
import yaml

root = Path(__file__).resolve().parents[1]
base = root / "verification/porting"
source = base / "sky_input2_compact_switches"
target = base / "sky_input2_compact_sw3_ac"
(target/"tb").mkdir(parents=True, exist_ok=True)
(target/"datasheets/points").mkdir(parents=True, exist_ok=True)
for path in (source/"tb").glob("*.spice"):
    (target/"tb"/path.name).write_bytes(path.read_bytes())
header = "# SPDX-FileCopyrightText: 2026 Santiago Hofwimmer\n# SPDX-License-Identifier: Apache-2.0 WITH SHL-2.1\n"
data = pd.read_csv(root/"doc/porting/evidence/sky_compact_codes_sw3.csv")
for (c,t,v,b), group in data[data.dc_screen_pass].groupby(["corner_mos","temp","vdd","bias_factor"]):
    name = f"{c}_{t}C_{round(v*1000)}mV_bias_" + str(b).replace(".","p") + ".yaml"
    sheet = yaml.safe_load((base/"sky_input2_compact_ladder/datasheets/points"/name).read_text())
    sheet["parameters"].update(gcode=sorted(map(int, group.gcode)), switch_copies=[3])
    (target/"datasheets/points"/name).write_text(header + yaml.safe_dump(sheet, sort_keys=False))
(target/"settings.json").write_bytes((source/"settings.json").read_bytes())
