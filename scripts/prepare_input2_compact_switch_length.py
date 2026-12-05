#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Santiago Hofwimmer
# SPDX-License-Identifier: Apache-2.0 WITH SHL-2.1
"""Shorten active NMOS switches while holding PMOS and dummy lengths fixed."""
from pathlib import Path
import shutil
import yaml

root = Path(__file__).resolve().parents[1] / "verification/porting"
source = root / "sky_input2_compact_switches"
target = root / "sky_input2_compact_switch_length"
(target / "tb").mkdir(parents=True, exist_ok=True)
(target / "datasheets/points").mkdir(parents=True, exist_ok=True)
shutil.copyfile(source / "settings.json", target / "settings.json")
for deck in (source / "tb").glob("*.spice"):
    lines = deck.read_text().splitlines(keepends=True)
    count = 0
    for i, line in enumerate(lines):
        if line.startswith("XMSW") and "sky130_fd_pr__nfet_01v8_lvt" in line:
            assert line.count(" L=0.35 ") == 1
            lines[i] = line.replace(" L=0.35 ", " L={{switch_n_l}} ")
            count += 1
    assert count == 9, (deck, count)
    (target / "tb" / deck.name).write_text("".join(lines))
header = "# SPDX-FileCopyrightText: 2026 Santiago Hofwimmer\n# SPDX-License-Identifier: Apache-2.0 WITH SHL-2.1\n"
for name, codes in [("tt_0C_1450mV_bias_0p85", [0, 3]), ("fs_80C_1450mV_bias_0p9", [30, 31])]:
    path = root / "sky_input2_compact_ladder/datasheets/points" / (name + ".yaml")
    sheet = yaml.safe_load(path.read_text())
    sheet["parameters"].update(gcode=codes, switch_copies=[3], switch_n_l=[.15, .20, .35])
    (target / "datasheets/points" / path.name).write_text(header + yaml.safe_dump(sheet, sort_keys=False))
