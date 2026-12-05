#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Santiago Hofwimmer
# SPDX-License-Identifier: Apache-2.0 WITH SHL-2.1
"""Replay the compact-bank vector calibration in scalar DC and both AC benches."""
import argparse
from pathlib import Path
import pandas as pd
import yaml

root = Path(__file__).resolve().parents[1]
base = root / "verification/porting"
source = base / "sky_input2_compact_switches"
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--switch-copies", type=int, choices=[3, 4], default=3)
copies = parser.parse_args().switch_copies
target = base / f"sky_input2_compact_sw{copies}_ac"
(target/"tb").mkdir(parents=True, exist_ok=True)
(target/"datasheets/points").mkdir(parents=True, exist_ok=True)
for path in (source/"tb").glob("*.spice"):
    (target/"tb"/path.name).write_bytes(path.read_bytes())
header = "# SPDX-FileCopyrightText: 2026 Santiago Hofwimmer\n# SPDX-License-Identifier: Apache-2.0 WITH SHL-2.1\n"
data = pd.read_csv(root / f"doc/porting/evidence/sky_compact_codes_sw{copies}.csv")
for (c,t,v,b), group in data[data.dc_screen_pass].groupby(["corner_mos","temp","vdd","bias_factor"]):
    name = f"{c}_{t}C_{round(v*1000)}mV_bias_" + str(b).replace(".","p") + ".yaml"
    sheet = yaml.safe_load((base/"sky_input2_compact_ladder/datasheets/points"/name).read_text())
    sheet["parameters"].update(gcode=sorted(map(int, group.gcode)), switch_copies=[copies])
    (target/"datasheets/points"/name).write_text(header + yaml.safe_dump(sheet, sort_keys=False))
(target/"settings.json").write_bytes((source/"settings.json").read_bytes())
