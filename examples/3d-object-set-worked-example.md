# Worked example: a 3D-style reference set of one object

The author's own process, shown as one example of the method: building a full set of 3D-style images of one real object for a documentary-style explainer, where every part must match real sources.

[Back to the README](../README.md)

## Goal

A complete image set for one object, of a quality where parts can separate, rotate and be seen from every side, and where nothing is invented.

## What a full set contains

| Group | Images |
|---|---|
| Exterior | 4 angles |
| Exploded view (parts pulled apart) | 2 angles |
| Cross-section | Left and right |
| Interior detail | Close-ups |
| Single parts | One per important part |
| Assembly | In-between frames of the parts coming together |

For one object this came to about 35 images.

## Who does what

| Step | Who | Output |
|---|---|---|
| Collect real references: technical drawings, manuals, photographs | Manager, with the author | Reference folder |
| Source table: one row per part | Mid-size Claude model | `sources.csv`: source id, document, figure, file |
| Completeness check | Python | PASS or FAIL lines |
| One trial image | Image tool, with references attached | One image on a plain neutral ground |
| Approval of the trial | The author | Yes or changes |
| Full set | Image tool, with references | About 35 images |
| Visual comparison | Written into the report side by side for a person | Report |

## Steps

1. **Study the best example of the style first**, then write down the complete set (the table above) before making anything.
2. **Collect real references.** Text-only descriptions are not enough: objects generated from text alone did not match the real manual (in one case, a 1944 manual showed a different pressure tank and gun than the generated version).
3. **Build the source table.** Every part has a source id, document, figure and file. A part without a source is never invented; it is flagged to the author.
4. **Make one trial image** of the object on a plain, empty ground and wait for approval. Objects placed inside a detailed setting looked worse than on a plain ground (an aircraft in the air, a tank on empty terrain, a simple background).
5. **Make the full set** only after the trial is approved.
6. **Check with Python** for everything measurable.
7. **Write the visual comparison** side by side into the report, because Python cannot judge likeness.
8. **Leave weak parts out.** If a part or an angle comes out weak, it is not regenerated again and again; it is left unused, and the set is shown as it is.

## Python checks

| Check | Pass when |
|---|---|
| Every file in the plan exists | No missing file |
| File names follow the naming rule | No name breaks the pattern |
| Count per angle and group | Matches the plan |
| Source table complete | No part without a row, no empty cell |

A small sketch of the source table check:

```python
import csv, pathlib, sys
rows = list(csv.DictReader(open(sys.argv[1], encoding="utf-8")))
need = ["part", "source_id", "document", "figure", "file"]
empty = [r.get("part", "?") for r in rows if any(not (r.get(k) or "").strip() for k in need)]
missing = [r["file"] for r in rows if r.get("file") and not pathlib.Path(r["file"]).exists()]
print(f"parts {len(rows)}, incomplete rows {len(empty)}, missing files {len(missing)}")
print("PASS" if not empty and not missing else "FAIL", *empty, *missing)
```

## What we do now and why

| Situation | What to do | Why |
|---|---|---|
| The output must match a real object | Real drawings, manuals and photographs as references | Text-only results drifted from the real source |
| A part has no source | Flag it to the author | Parts are never invented |
| A set of many images | Scope the whole set, study the style, make one trial | A set started before the style was studied was not what was wanted |
| Choosing a background | A plain, empty ground | Objects inside detailed settings looked worse |
| A weak part or angle | Leave it out and show what you have | Endless regeneration does not converge |

## Use it for other work

*Idea, not something the author has done.* The same pattern fits any output that must match a real source part by part: a technical manual's illustrations, a product's spare parts list, a legal summary that must cite each clause. Keep the source table, the completeness check, the one trial, and the honest "no source, flagged" rule.
