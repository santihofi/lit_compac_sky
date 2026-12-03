#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Santiago Hofwimmer
# SPDX-License-Identifier: Apache-2.0 WITH SHL-2.1
"""Measure the gain and bandwidth cost of parallel copies in the trim switches."""
import argparse
import re
from pathlib import Path
import yaml

root = Path(__file__).resolve().parents[1]
base = root / "verification/porting"
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--compact-ladder", action="store_true")
args = parser.parse_args()
source = base / ("sky_input2_compact_ladder" if args.compact_ladder else "sky_input2_pair_global_ac")
target = base / ("sky_input2_compact_switches" if args.compact_ladder else "sky_input2_trim_switch_copies")
(target / "tb").mkdir(parents=True, exist_ok=True)
(target / "datasheets/points").mkdir(parents=True, exist_ok=True)
for path in sorted((source / "tb").glob("*.spice")):
    lines = path.read_text().splitlines(keepends=True)
    count = 0
    for i, line in enumerate(lines):
        if line.startswith("XMSW"):
            lines[i], edits = re.subn(r"((?:mult|m)=\{\{[\d.]+\*)power_m(\}\})", r"\1switch_copies\2", line)
            assert edits == 2, line
            count += 1
    assert count == 18, count
    (target / "tb" / path.name).write_text("".join(lines))
header = "# SPDX-FileCopyrightText: 2026 Santiago Hofwimmer\n# SPDX-License-Identifier: Apache-2.0 WITH SHL-2.1\n"
names = ["ff_27C_1500mV_bias_0p9", "fs_80C_1450mV_bias_0p9"]
if args.compact_ladder:
    names += ["ss_27C_1500mV_bias_0p9", "ss_80C_1450mV_bias_0p9"]
for name in names:
    sheet = yaml.safe_load((source / f"datasheets/points/{name}.yaml").read_text())
    sheet["parameters"]["switch_copies"] = [3, 4, 6] if args.compact_ladder else [3, 6]
    (target / f"datasheets/points/{name}.yaml").write_text(header + yaml.safe_dump(sheet, sort_keys=False))
(target / "settings.json").write_bytes((source / "settings.json").read_bytes())
if args.compact_ladder:
    (target / "README.md").write_text("Compare three, four and six active trim switch groups on the compact ladder at nominal FF and SS, hot FS and hot SS. The seven six-group settings replay the preceding ladder.\n")
else:
    (target / "README.md").write_text("""# Active gain-trim switch copies

Compare three and six unit groups for each active gain-trim transmission gate.
Each group retains the original NMOS to PMOS multiplicity ratio.
Core, receiver, resistor bank and dummy devices retain six-copy geometry.
Test nominal FF code 14 and hot FS codes 30 and 31 at 1.45 V, with ideal current factor 0.9.
Six groups replay the preceding circuit at each setting.
The changed switch conductance can shift gain and shape, so each speed comparison requires a DC replay or recalibration.
""")
