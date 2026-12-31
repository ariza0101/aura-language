import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def test_manifest_points_to_existing_language_specification_and_policies():
    manifest = json.loads((ROOT / "aura.json").read_text(encoding="utf-8"))
    assert manifest["license"] == "MIT"
    assert manifest["language_specification"] == "docs/language-specification.md"
    assert (ROOT / manifest["language_specification"]).is_file()
    policies = manifest["project_policies"]
    assert set(policies) == {
        "license",
        "legal_release_policy",
        "security",
        "third_party_notices",
        "trademarks",
        "code_of_conduct",
        "support",
    }
    for path in policies.values():
        assert (ROOT / path).is_file(), path


def test_mit_license_contains_required_permission_and_disclaimer():
    license_text = (ROOT / "LICENSE").read_text(encoding="utf-8")
    assert "MIT License" in license_text
    assert "Permission is hereby granted" in license_text
    assert 'THE SOFTWARE IS PROVIDED "AS IS"' in license_text


def test_language_specification_documents_current_foundation_and_limits():
    spec = (ROOT / "docs/language-specification.md").read_text(encoding="utf-8")
    for section in (
        "## Lexical rules",
        "## Grammar (EBNF)",
        "## Operator precedence",
        "## Values and semantics",
        "## Variables, scopes, and functions",
        "## Collections",
        "## Built-ins",
        "## Errors and limits",
        "## Conformance rule",
    ):
        assert section in spec
    assert "not a security sandbox" in spec
    assert "not implemented" in spec.lower()


def test_security_and_third_party_policies_do_not_claim_legal_immunity():
    security = (ROOT / "SECURITY.md").read_text(encoding="utf-8")
    legal = (ROOT / "docs/legal-and-release-policy.md").read_text(encoding="utf-8")
    notices = (ROOT / "THIRD_PARTY_NOTICES.md").read_text(encoding="utf-8")
    assert "not a security sandbox" in security
    assert "does not guarantee" in legal
    assert "licence" in notices.lower()
