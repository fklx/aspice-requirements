# A-SPICE requirements documentation

Repository: [`fklx/aspice-requirements`](https://github.com/fklx/aspice-requirements)

This repository provides an A-SPICE-aligned requirements hierarchy implemented
with Sphinx-Needs. All maintained documentation sources are Markdown files.

## Build locally

```powershell
python -m venv .venv
.venv\Scripts\python -m pip install -e .
.venv\Scripts\python -m sphinx -W --keep-going -b html docs docs\_build\html
```

Open `docs/_build/html/index.html` after the build completes.

## Taxonomy

| Artifact | A-SPICE process | Need directive | ID prefix |
| --- | --- | --- | --- |
| Stakeholder requirement | SYS.1 | `stakeholder_req` | `STKH_` |
| System requirement | SYS.2 | `system_req` | `SYS_` |
| Software requirement | SWE.1 | `software_req` | `SWE_` |
| Hardware requirement | HWE.1 | `hardware_req` | `HWE_` |
| System architecture | SYS.3 | `system_arch` | `SYSARCH_` |
| Software architecture | SWE.2 | `software_arch` | `SWEARCH_` |
| Hardware architecture | HWE.2 | `hardware_arch` | `HWEARCH_` |
| Verification criterion | SYS.4/SWE.4/HWE.3 | `verification` | `VER_` |
| Test case | SYS.5/SWE.5/SWE.6/HWE.4 | `test_case` | `TEST_` |

Schema rules in `docs/schemas.json` enforce IDs, required metadata, A-SPICE
process assignments, and valid traceability targets during every build.
