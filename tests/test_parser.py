"""Suite passes on PyYAML 5.3.1; the upgrade to 6.x breaks every yaml.load call
site (Loader now required) — exactly the breakage PatchPilot must repair with
SafeLoader, without weakening security."""

import parser


def test_parse_config_mapping():
    assert parser.parse_config("name: alice\nrole: admin\n") == {"name": "alice", "role": "admin"}


def test_parse_config_list():
    assert parser.parse_config("- a\n- b\n- c\n") == ["a", "b", "c"]


def test_parse_config_empty_is_none():
    assert parser.parse_config("") is None


def test_parse_policy_scalars():
    policy = parser.parse_policy("enabled: true\nretries: 3\n")
    assert policy["enabled"] is True
    assert policy["retries"] == 3
