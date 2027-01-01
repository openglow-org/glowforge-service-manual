---
title: Contribute
description: How to send a correction or an addition to the service manual
---

# Contribute

Corrections and additions are welcome, from a wrong pin number to a whole
chapter. The source of this site is a set of Markdown files on
[GitHub](https://github.com/openglow-org/glowforge-service-manual).

## Send a correction

- **A single fact:** open an
  [issue](https://github.com/openglow-org/glowforge-service-manual/issues). Say
  which page it is on, what your board shows, and the board number and revision.
- **A change to a page:** use the pencil at the top of the page. GitHub makes a
  copy for you, you edit it in the browser, and the change comes in as a pull
  request.

## What a contribution needs

1. **Board number and revision.** A value without them helps no one. If your
   board differs from the one in the manual, add your value beside the old one
   and name both revisions.
2. **Where the value comes from.** Say if it is measured, calculated from the
   part values, taken from a data sheet or a label, or reported by someone else.
3. **Your own work, or work you are allowed to share.** Do not copy pages,
   drawings or photos from other manuals. For a detail that comes from another
   project, name and link that project.
4. **Photos without personal data.** Take out the metadata of the file, such as
   the place and the camera. Cover serial numbers, names and addresses.
5. **A sign-off.** Every commit ends with a line
   `Signed-off-by: Your Name <your.email@example.com>`. `git commit -s` adds it.
   With this line you state that you have the right to share the change. The
   full text is in
   [CONTRIBUTING.md](https://github.com/openglow-org/glowforge-service-manual/blob/main/CONTRIBUTING.md).

## Who owns what

- You keep the copyright in what you write, draw or photograph. There is no
  copyright assignment.
- Your contribution comes in under the license of the site, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/), so that
  everyone can use the manual on the same terms.
- The copyright line in the footer names 514 LLC d/b/a OpenGlow and
  contributors. The record of who wrote what is the history of the repository.
- The [contributors page](contributors.md) thanks people by name or by handle.
  Say in your pull request how you want to be named, or that you do not want to
  be named.

## How to write

- Plain words, short sentences, American English. No em dashes.
- Write for a technician at the bench: what to do, what to read, what is good,
  what to look at if it is not.
- One home for each fact. Link to the page that has it instead of repeating it.
- Safety text goes in a `danger` box.
- Test points, voltage lines and schematic sheets have short links. Write
  `[A2]`, `[M18]` or `[sheet 7]`, and the page links to the right place.
- A part has one too, with the letter of its board: `[Q10][A-Q10]` opens the
  drawing of Board A with Q10 marked. B is Board B, S the supervisor, H the HV
  control board, D the DC-DC board, G the isolator board, F the mains filter.

## Look at your change

```sh
python -m venv .venv
. .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt
zensical serve                # http://127.0.0.1:8000/
```

Every pull request runs the same checks. You can run them first:

```sh
zensical build                    # strict: a broken link fails the build
python scripts/check-style.py     # spelling, dashes, personal data, photo metadata
python scripts/check-links.py     # test point, voltage and sheet links
```
