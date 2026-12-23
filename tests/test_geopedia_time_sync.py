"""Freeze both original Geopédia texts without making the article a solver."""
from decimal import Decimal
import hashlib
import json
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
FIXTURE = ROOT / "fixtures/geopedia-time-sync/0.1.0/catalog.json"


class GeopediaTimeSyncTest(unittest.TestCase):
    def test_both_source_locales_and_scope_are_exact(self):
        article = json.loads(FIXTURE.read_text(encoding="utf-8"))
        assert article["version"] == "0.1.0"
        assert article["article_id"] == "geopedia_time_sync"
        assert article["scope"] == "read_only_reference"
        assert article["source"]["original_revision"] == "bb4b6fc15fde66c893e6b1059a47b3425388e0f4"
        assert article["source"]["localization"] == {
            "en-US": "game/localization/en_US.po",
            "pt-BR": "game/localization/pt_BR.po",
        }
        assert set(article["text"]) == set(article["display_note"]) == {"en-US", "pt-BR"}
        assert all(
            set(locale) == {"title", "example", "unit_effect", "model_limit"}
            for locale in article["text"].values()
        )
        encoded = json.dumps(article["text"], ensure_ascii=False, sort_keys=True, separators=(",", ":"))
        assert hashlib.sha256(encoded.encode()).hexdigest() == (
            "2f3b07c4d8cc47ca10b155ff12f2889b82d06172e6bd6158a8eb93d9ebaec4e3"
        )


    def test_original_article_has_one_canonical_section(self):
        guide = (ROOT / 'specs/geopedia-survey-reference.md').read_text(encoding='utf-8')
        heading = '## Time synchronization · Sincronização temporal'
        self.assertEqual(guide.splitlines().count(heading), 1)
        section = guide.split(heading + '\n', 1)[1].split('\n## ', 1)[0]
        for witness in ('../fixtures/geopedia-time-sync/0.1.0/catalog.json',
                        'sensor time plus the estimated offset', 'shortest-path SLERP',
                        'do not clamp to an endpoint or extrapolate', '**0.10 m**',
                        'not an acceptance tolerance'):
            self.assertIn(witness, section)

    def test_straight_pass_example_is_not_an_offset_estimator(self):
        speed = Decimal("10")
        offset = Decimal("0.02")
        epoch = Decimal("2")
        assert epoch + offset == Decimal("2.02")
        assert epoch - offset == Decimal("1.98")
        assert speed * offset == Decimal("0.20")
        # A timing correction of 0.02 s and a mounting offset of 0.20 m
        # yield the same shift at this one constant speed.
        assert speed * (epoch + offset) == speed * epoch + Decimal("0.20")
        # At a second speed, the mounting offset no longer explains the shift.
        assert Decimal("5") * offset == Decimal("0.10")
        assert Decimal("5") * offset != Decimal("0.20")
