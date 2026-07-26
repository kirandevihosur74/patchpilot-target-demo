# Config Service (intentionally vulnerable demo target)

> ⚠️ **INTENTIONALLY VULNERABLE — DO NOT DEPLOY.**
> This repo pins `PyYAML==5.3.1` and parses untrusted YAML with `yaml.load()` on
> purpose. It exists so [PatchPilot](https://github.com/kirandevihosur74/PatchPilot)
> can scan it, prove the vulnerability is reachable, patch it, and open a PR.

A tiny service that parses YAML config documents.

## The vulnerability

`PyYAML==5.3.1` is affected by **CVE-2020-14343** (PYSEC-2021-142): a crafted YAML
document reaches arbitrary code execution. `parser.py` calls `yaml.load()` with no
`Loader` — the reachable, untrusted sink.

## Run the tests

```bash
pip install -r requirements.txt pytest
python -m pytest -q
```
