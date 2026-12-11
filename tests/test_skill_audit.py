from pathlib import Path

from marketing_ops_tools.skill_audit import audit_skills

SKILLS_DIR = Path(__file__).resolve().parent.parent / "skills"


def test_repo_skills_have_valid_frontmatter_and_zero_collisions():
    report = audit_skills(SKILLS_DIR)
    assert report["count"] == 16
    assert report["errors"] == []
    assert report["collisions"] == []


def test_brand_leak_scanner_catches_banned_terms(tmp_path: Path):
    s = tmp_path / "demo"
    s.mkdir()
    (s / "SKILL.md").write_text("---\nname: demo\ndescription: Demo skill\n---\nMention SecretBrand here.\n")
    report = audit_skills(tmp_path, banned_terms=["SecretBrand"])
    assert len(report["leaks"]) == 1
    assert report["leaks"][0]["term"] == "SecretBrand"


def test_collision_detector_catches_near_duplicate_names(tmp_path: Path):
    for name in ("ad-creative", "ads-creative"):
        d = tmp_path / name
        d.mkdir()
        (d / "SKILL.md").write_text(f"---\nname: {name}\ndescription: Desc\n---\nBody.\n")
    report = audit_skills(tmp_path, similarity_threshold=0.80)
    assert len(report["collisions"]) == 1
