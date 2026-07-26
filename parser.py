"""Config parsing for the demo service.

Intentionally vulnerable: parses untrusted YAML with ``yaml.load()`` and no
``Loader`` — the reachable sink for CVE-2020-14343 (PyYAML <= 5.3.x, arbitrary
code execution). Do not deploy.
"""

import yaml


def parse_config(text: str) -> dict:
    """Parse an untrusted YAML config document (the vulnerable, reachable sink)."""
    return yaml.load(text)


def parse_policy(text: str) -> dict:
    """Parse an access-policy document."""
    return yaml.load(text)
