"""Config parsing for the demo service.

Previously vulnerable: parses untrusted YAML with ``yaml.load()`` and no
``Loader`` — the reachable sink for CVE-2020-14343 (PyYAML <= 5.3.x, arbitrary code
execution). Now fixed with yaml.SafeLoader to safely parse YAML.
"""

import yaml


def parse_config(text: str):
    """Parse an untrusted YAML config document (now safe)."""
    return yaml.load(text, Loader=yaml.SafeLoader)


def parse_policy(text: str) -> dict:
    """Parse an access-policy document (now safe)."""
    return yaml.load(text, Loader=yaml.SafeLoader)