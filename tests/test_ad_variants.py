from pathlib import Path

import pytest

from marketing_ops_tools import ad_variants

pytestmark = pytest.mark.skipif(not ad_variants.HAVE_PIL, reason="Pillow not installed")


def test_validate_name_parts():
    assert ad_variants.validate_name_parts("US", "EN", "R2", "craft-detail", "v1") == []
    errs = ad_variants.validate_name_parts("USA", "ENG", "X1", "Bad Concept", "1")
    assert len(errs) == 5


def test_generate_variants_produces_three_sizes_guides_and_contact_sheet(tmp_path: Path):
    from PIL import Image, ImageDraw

    master = tmp_path / "master.png"
    im = Image.new("RGB", (1200, 1200), (242, 238, 230))
    draw = ImageDraw.Draw(im)
    draw.rectangle((300, 300, 900, 900), fill=(30, 60, 58))
    im.save(master)

    out_dir = tmp_path / "out"
    manifest = ad_variants.generate_variants(
        master,
        out_dir,
        market="US",
        language="EN",
        route="R2",
        concept="craft-detail",
        version="v1",
    )
    assert len(manifest["rows"]) == 3
    for fmt, expected_size in ad_variants.TARGETS.items():
        fn = out_dir / f"US_EN_R2_craft-detail_{fmt}_v1.png"
        assert fn.exists()
        assert Image.open(fn).size == expected_size
        assert (out_dir / "review" / f"US_EN_R2_craft-detail_{fmt}_v1_GUIDE.png").exists()
    assert (out_dir / "review" / "US_EN_R2_craft-detail_v1_CONTACT.png").exists()
    assert (out_dir / "README.md").exists()
    # Padded 9:16 keeps content inside the safe band, well under the 1.5% collision threshold.
    row_916 = next(r for r in manifest["rows"] if r["format"] == "9:16")
    assert max(row_916["in_ui_zone"]) < 0.015
