# Skill Library

Curated collection of reusable AI agent skills for the Hermes and ECC (Everything Claude Code) ecosystems, plus a dated review of third-party skills Eli evaluated on 2026-10-03.

## What is in here

| Path | Contents |
|---|---|
| `2026-10-03/README.md` | The 57-item skill review from 2026-10-03: what was installed, saved, or rejected, and why. |
| `2026-10-03/references/` | SKILL.md files saved for manual install. These are candidates for the Hermes skills engine because it treats any `.md` under a skill root as a candidate. |
| `2026-10-03/sources/` | Git submodules pointing at upstream skill repos. |
| `scripts/validate_skills.py` | Validation script that checks frontmatter, duplicate skill names, and broken local links. |
| `requirements.txt` | Empty. The library itself has no runtime dependencies. |
| `setup.sh` / `setup.bat` | No-op setup stubs for POSIX and Windows shells. |

## Architecture

```mermaid
flowchart LR
    A[Git clone with submodules] --> B[2026-10-03]
    B --> C[references/ SKILL.md files]
    B --> D[sources/ submodules]
    C --> E[Hermes skills engine]
    D --> E
    E --> F[scripts/validate_skills.py runs a check]
```

## Install and usage

Skills here are consumed by an agent runtime (Hermes or ECC), not imported by Python or Node. Clone with submodules so the `sources/` references resolve:

```bash
git clone --recurse-submodules https://github.com/Eli-Mira/skill-library.git
cd skill-library
```

To pull the submodules after a plain clone:

```bash
git submodule update --init --recursive
```

There is no runtime to build and no dependency to install. `setup.sh` and `setup.bat` are deliberate no-ops:

```bash
bash setup.sh          # prints a confirmation, installs nothing
```

or on Windows:

```bat
setup.bat
```

## Validate

Run the bundled validation script with a system Python 3 (no packages needed; it uses only the standard library):

```bash
python scripts/validate_skills.py
```

It checks every `.md` file under `2026-10-03/` (excluding `README.md` files) and fails with a non-zero exit code if any of these are true:

- the file has no YAML frontmatter,
- the frontmatter lacks a non-empty `name` or `description` field,
- a skill name appears more than once across the tree,
- a local markdown link points at a file that does not exist.

## Contributing

1. Put a new skill's `SKILL.md` in `2026-10-03/references/`.
2. Add any reference material next to it.
3. Run `python scripts/validate_skills.py` and make sure it passes.
4. Update the `2026-10-03/README.md` review notes if the skill came out of a review.

## License

MIT. See [LICENSE](LICENSE).