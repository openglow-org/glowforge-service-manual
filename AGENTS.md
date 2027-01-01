# AGENTS.md

Instructions for AI coding agents that work in this repository. A human
contributor is welcome to read it too: it is the same set of rules.

This repository is the source of <https://docs.openglow.org/>, the service
manual for the hardware of Glowforge brand lasers. People open live equipment
with these pages beside them. A wrong value can hurt someone, so a value
without a source does not go in.

## Build and test

```sh
python -m venv .venv && . .venv/bin/activate
pip install -r requirements.txt
zensical serve                    # preview on http://127.0.0.1:8000/
zensical build                    # strict: a broken link fails the build
python scripts/check-style.py
python scripts/check-links.py     # after the build
```

A pull request runs the build and both scripts. A red check blocks the merge.
Look at a changed page at 1400 px, 768 px and 390 px, in both color schemes.

## Safety

- Every page of a section about a dangerous circuit opens with the danger box
  of that section. The warnings are short, in bold, and never softened.
- A warning comes before the step that it protects.
- Never describe how to defeat a switch, an interlock or a protection circuit.
- Say which ground a point belongs to. A scope clip on the wrong ground is a
  short through the scope.

## Facts

- **Board number and revision.** Every drawing, table and value belongs to a
  board that the page names with number and revision. A value from another
  revision goes beside the old one, with both revisions named.
- **Say where a value comes from:** measured, calculated from the part values,
  read from a data sheet or a label, or reported by someone else. Never present
  one as another.
- **Credit.** What comes from another project and is not confirmed first hand
  is marked `*`, drawn as a blue dashed line, and credited on the contributors
  page.
- **Never fill a gap with a plausible number.** Leave the value out, or say
  that the part has no marking.
- **One home.** Link to the page that has a fact, never repeat it. The control
  board, the sensors, the motion system and the firmware are described on
  <https://docs.forgefirm.org/>: link there.
- **The manual is for every owner of the hardware.** Nothing about the state of
  one single unit, no serial numbers, no names.
- **Present state only.** No history of how a page came to be, no plans, no
  "coming soon", no empty tables or sections. A system gets its section when
  there is content for it.
- Outside parts such as fans are described by their ratings.

## Pages

- One folder for each system: `docs/<system>/`, with its own `images/` and its
  own entry in `nav` of `mkdocs.yml`. The power supply is the model: overview,
  hazards, boards and connectors, theory, service pages, drawings, schematic.
- The short links are defined in `includes/links.md`: `[A2]`, `[M18]`,
  `[ribbon 3]`, `[sheet 7]`. Use them wherever a page names a test point, a
  voltage line, a ribbon pin or a sheet.
- A part has a short link with the letter of its board: `[Q10][A-Q10]` is Q10
  on Board A. Letters: A, B, S (supervisor), H (HV control), D (DC-DC),
  G (isolator), F (mains filter). Where a step tells the reader to check or
  replace a part, link its name, so that the reader can find it on the board.
  Boards use the same names again: check the board in the schematic first.
- A test point has an empty anchor over its photo, placed in percent of the
  picture. A new photo of the same board needs new places.
- A part has an empty anchor over its drawing, as large as the part, in
  percent of the drawing. A changed drawing needs new places.

## Drawings and photos

- Drawings are SVG, with a white background, readable at 1000 px width, and
  open in full size with a click. No image of a table, no ASCII art.
- Every drawing carries the OpenGlow name, the copyright line, the license, and
  the board number with its revision. Every schematic sheet also carries the
  logo, the danger lines and the notice that it is reverse engineered.
- A photo shows the board and nothing else. Strip its metadata: place, camera,
  owner, and the tags that some tools add about how a file was made.
  `check-style.py` rejects what it can detect.
- Never copy pages, drawings or photos from the manuals of a manufacturer.

## Writing

- American English, plain words, short sentences, one idea each. No em dashes.
- Write for a technician at the bench: what to do, what to read, what is good,
  what to look at if it is not. A procedure is numbered steps.
- No paths, names or addresses from anyone's computer or workbench.
- No legal advice, and no statement that a law or a standard does or does not
  apply. The disclaimers are on the Safety page and in the footer.

## Commits

- Commit and push only when asked. Never rewrite published history.
- The author and the committer of a commit is the person who is responsible for
  it. Never list an AI assistant as an author or a co-author, and never add an
  AI attribution line to a commit message or a pull request.
- Every commit that someone contributes carries a `Signed-off-by` line, see
  [CONTRIBUTING.md](CONTRIBUTING.md).
- A commit message says what changed and how the fact was obtained, in the
  present tense.
- No build output, no working notes, no plans, no status files.
- A new script carries the copyright line of the project and
  `SPDX-License-Identifier: CC-BY-SA-4.0`. Line endings are LF.
