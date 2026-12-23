import json
from pathlib import Path
import unittest

FIXTURE = Path(__file__).resolve().parents[1] / "fixtures/original-campaign-response-voices/0.1.0/catalog.json"

CORRECTED = FIXTURE.parents[1] / "0.1.1/catalog.json"

class OriginalCampaignResponseVoicesTest(unittest.TestCase):
    def test_every_original_expansion(self):
        data = json.loads(FIXTURE.read_text(encoding="utf-8"))
        self.assertEqual(data["scope"], "original_recording_cues_not_live_failure_or_variant_state")
        self.assertEqual(data["source"]["original_revision"], "bb4b6fc15fde66c893e6b1059a47b3425388e0f4")
        self.assertEqual([r["mission_id"] for r in data["missions"]], [f"HIST-{n:02}" for n in range(1, 12)])
        seen = set()
        for row in data["missions"]:
            mid = row["mission_id"]
            slug = mid.lower().replace("-", "_")
            self.assertEqual(len(row["cues"]), 3)
            failure, rework, calm = row["cues"]
            self.assertEqual(failure, dict(id=f"on_fail_{slug}", speaker_id="inspetora_bia", program_id=mid,
                kind="failure", fallback_seconds=4, text={
                    "en-US": f"QC audit rejected the {mid} batch; check RMSE, coverage, or privacy redaction before resubmitting.",
                    "pt-BR": f"Auditoria do CQ reprovou o lote de {mid}; verifique RMSE, cobertura ou privacidade antes do reenvio."}))
            self.assertEqual(rework, dict(id=f"on_rework_{slug}", speaker_id="eng_arnaldo", program_id=mid,
                kind="rework", fallback_seconds=4, text={
                    "en-US": f"Rework {mid}: keep prior custody intact and recapture only the gapped segments.",
                    "pt-BR": f"Retrabalho {mid}: preserve o lote anterior e capture somente os trechos com lacuna."}))
            self.assertEqual(calm, dict(id=f"{slug}_calm_calm_intro", speaker_id="dona_clara", program_id=f"{mid}-CALM",
                kind="calm_intro", fallback_seconds=4, text={
                    "en-US": f"Calm Route for {mid}: municipality-protected corridor with identical payout and QC goals.",
                    "pt-BR": f"Rota Calma de {mid}: corredor protegido pela prefeitura com o mesmo pagamento e metas de CQ."}))
            for cue in row["cues"]:
                self.assertNotIn(cue["id"], seen)
                seen.add(cue["id"])
        self.assertEqual(len(seen), 33)

    def test_archive_contains_no_live_state_changes(self):
        data = json.loads(FIXTURE.read_text(encoding="utf-8"))
        self.assertEqual(set(data), {"version", "scope", "source", "missions"})
        for row in data["missions"]:
            self.assertEqual(set(row), {"mission_id", "cues"})
            for cue in row["cues"]:
                self.assertEqual(set(cue), {"id", "speaker_id", "program_id", "kind", "fallback_seconds", "text"})

    def test_complete_generated_recording_ids_and_unchanged_content(self):
        legacy = json.loads(FIXTURE.read_text(encoding="utf-8"))
        canonical = json.loads(CORRECTED.read_text(encoding="utf-8"))
        self.assertEqual(canonical["version"], "0.1.1")
        self.assertEqual(canonical["source"]["cue_id_lines"], [340, 341])
        ids = set()
        for row, prior in zip(canonical["missions"], legacy["missions"], strict=True):
            self.assertEqual(row["mission_id"], prior["mission_id"])
            slug = row["mission_id"].lower().replace("-", "_")
            for cue, old in zip(row["cues"], prior["cues"], strict=True):
                expected = dict(old)
                if cue["kind"] in ("failure", "rework"):
                    expected["id"] = f"{slug}_{old['id']}"
                self.assertEqual(cue, expected)
                self.assertNotIn(cue["id"], ids)
                ids.add(cue["id"])
        self.assertEqual(len(ids), 33)
        prior = json.loads(FIXTURE.read_text(encoding="utf-8"))
        prior["version"] = "0.1.1"
        prior["source"]["cue_id_lines"] = [340, 341]
        prior["missions"] = canonical["missions"]
        self.assertEqual(canonical, prior)
