# OpenGlow Service Manual for Glowforge Basic/Plus/Pro Lasers

The source of [docs.openglow.org](https://docs.openglow.org/), a service
manual for the hardware of Glowforge brand lasers: how each system is built,
how it works, how to test it, and how to repair it.

**Danger.** The machine contains line voltage, about 400 V DC, and 12,000 V or
more for the laser tube. Any of these can kill, even after the power cord is
unplugged. Service by trained, qualified professionals only.

The manual is a draft. It was reverse engineered from the hardware. It is not
guaranteed to be complete or accurate, and it comes without any warranty.

Built with [Zensical](https://zensical.org/) from `mkdocs.yml`, published by
GitHub Pages.

## Preview locally

```sh
python -m venv .venv
. .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt
zensical serve                # http://127.0.0.1:8000/
```

Or open the repository in VS Code and choose **Reopen in Container**. The dev
container in `.devcontainer/` carries the generator. Run `zensical serve` in
its terminal: the port is forwarded and the browser opens on it. Docker or
Podman, either runs it.

`zensical build` writes the site to `site/`. The build is strict: a broken
link fails it.

## Checks

Every pull request runs the strict build and two scripts, and a red check
blocks the merge:

```sh
zensical build
python scripts/check-style.py   # American English, no em dashes, no personal data in photos
python scripts/check-links.py   # test point, voltage and sheet links, in the built site
```

## Where things are

| Path | What it holds |
|---|---|
| `docs/` | The pages, one folder for each system of the machine |
| `docs/<system>/images/` | Drawings (SVG) and photos of that system |
| `includes/links.md` | The short links: `[A2]` test point, `[M18]` voltage, `[sheet 7]` schematic, `[Q10][A-Q10]` part Q10 on the drawing of Board A |
| `includes/abbreviations.md` | The abbreviations that show their meaning under the pointer |
| `includes/supply-danger.md` | The danger box at the top of every power supply page |
| `docs/assets/stylesheets/openglow.css` | The look: the same colors as docs.forgefirm.org |

## Contributing

Corrections and additions are welcome. [CONTRIBUTING.md](CONTRIBUTING.md) has
the sign-off that every contributed commit needs. The page
[Contribute](https://docs.openglow.org/contribute/) says what a contribution
needs, and [AGENTS.md](AGENTS.md) carries the rules for writing and drawing.

## Publishing

`deploy.yml` publishes `main` to GitHub Pages, but only while the repository
variable `DEPLOY_PAGES` is `true`. Pages sites are public even from a private
repository, so the variable stays unset until the site is ready to be seen.
`docs/CNAME` holds the address of the site. The short links start at the root of
that address, so the site needs a domain of its own and does not work in a
subfolder of another one.

## License

Copyright 2026 514 LLC d/b/a OpenGlow and contributors. Text, drawings and photos are licensed
[CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). The firmware file of the test controller contains code of
other projects under their own licenses, listed in
`docs/power-supply/files/firmware-licenses.txt`.

Glowforge is a trademark of Glowforge, Inc. This project is not affiliated with
or endorsed by Glowforge, Inc.
