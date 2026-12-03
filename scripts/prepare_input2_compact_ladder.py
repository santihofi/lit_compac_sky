#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Santiago Hofwimmer
# SPDX-License-Identifier: Apache-2.0 WITH SHL-2.1
"""Reduce series and parallel counts together in the six-copy trim ladder."""
from math import gcd
from pathlib import Path
import re
import yaml

root = Path(__file__).resolve().parents[1]
source = root / "verification/porting/sky_input2_pair_global_ac"
target = source.parent / "sky_input2_compact_ladder"
(target / "tb").mkdir(parents=True, exist_ok=True)
(target / "datasheets/points").mkdir(parents=True, exist_ok=True)
for path in sorted((source / "tb").glob("*.spice")):
    deck = path.read_text()
    for side in "PN":
        for bit, count in [(4, 8), (3, 4), (2, 2)]:
            pattern = rf"^XRS{bit}{side}\d+ .*?$"
            matches = list(re.finditer(pattern, deck, re.M))
            assert len(matches) == count
            segments = [m[0].split(maxsplit=3) for m in matches]
            design = segments[0][3]
            assert all(seg[3] == design for seg in segments)
            assert all(prev[1] == nxt[2] for prev, nxt in zip(segments, segments[1:]))
            assert segments[0][2] == f"t{bit}{side.lower()}"
            assert segments[-1][1] == f"t{bit-1}{side.lower()}"
            assert design.endswith("mult={{2.0*power_m}} m={{2.0*power_m}}")
            div = gcd(count, 12)
            series, parallel = count // div, 12 // div
            design = design.replace("{{2.0*power_m}}", str(parallel))
            nodes = [segments[0][2]] + [f"mid{bit}{side}{i}" for i in range(1,series)] + [segments[-1][1]]
            compact = [f"XRS{bit}{side}{i} {nodes[i+1]} {nodes[i]} {design}" for i in range(series)]
            old = "\n".join(m[0] for m in matches)
            assert deck.count(old) == 1
            deck = deck.replace(old, "\n".join(compact))
    (target / "tb" / path.name).write_text(deck)
for sheet in sorted((source / "datasheets/points").glob("*.yaml")):
    assert yaml.safe_load(sheet.read_text())["parameters"]["power_m"] == [6]
    (target / "datasheets/points" / sheet.name).write_bytes(sheet.read_bytes())
(target / "settings.json").write_bytes((source / "settings.json").read_bytes())
(target / "README.md").write_text("""# Compact gain-trim ladder

Both differential halves use the same unit resistors and binary weights.
The three largest sections use series/parallel counts 2/3, 1/3 and 1/6 in place of 8/12, 4/12 and 2/12.
The two smallest sections keep their original counts.
This reduces active resistor bodies per half from 204 to 51 and changes current per unit and voltage per section.
The comparison covers the same twenty measured code/current settings at ten PVT points.
""")
