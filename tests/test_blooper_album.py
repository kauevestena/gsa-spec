"""Original album capacity and consent: metadata, not privacy detection or export."""
import json
from pathlib import Path
import unittest


FIXTURE = Path(__file__).resolve().parents[1] / "fixtures/blooper-album/0.1.0/cases.json"


class OriginalBlooperAlbum(unittest.TestCase):
    def setUp(self):
        self.fixture = json.loads(FIXTURE.read_text(encoding="utf-8"))

    def test_seed_matches_original_scope(self):
        data = self.fixture
        self.assertEqual(data["schema_version"], "0.1.0")
        self.assertEqual(data["scope"], "original_prepared_blooper_album_membership")
        self.assertEqual(data["original_revision"], "bb4b6fc15fde66c893e6b1059a47b3425388e0f4")
        self.assertEqual(data["capacity"], 30)
        self.assertEqual(len(data["initial"]), 29)
        self.assertEqual(len(set(data["initial"])), len(data["initial"]))
        self.assertEqual(len(data["steps"]), 11)

    def test_exact_membership_order_and_consent(self):
        album = list(self.fixture["initial"])
        for event in self.fixture["steps"]:
            with self.subTest(event=event["id"]):
                op = event["op"]
                candidate = event.get("entry_id")
                outcome = {}
                if op == "add":
                    target = event.get("replace_id")
                    outcome["privacy_masked"] = True
                    if candidate in album:
                        status = "already_present"
                    elif len(album) < self.fixture["capacity"]:
                        album.append(candidate)
                        status = "added"
                    elif not event.get("confirm") or not target:
                        status = "needs_confirmation"
                    elif target not in album:
                        status = "needs_confirmation"
                        outcome["message_key"] = "album.error.replace_target_not_found"
                    else:
                        album[album.index(target)] = candidate
                        outcome["replaced_id"] = target
                        status = "replaced"
                    outcome["status"] = status
                    outcome.setdefault("message_key", {
                        "needs_confirmation": "album.prompt.full_confirm_replacement",
                        "added": "album.status.saved",
                        "replaced": "album.status.replaced",
                        "already_present": "album.status.already_saved",
                    }[status])
                elif op == "restore":
                    album = json.loads(json.dumps(album))
                else:
                    self.assertEqual(op, "remove")
                    outcome["removed"] = candidate in album
                    if outcome["removed"]:
                        album.remove(candidate)
                outcome.update(entries=album, count=len(album), first=album[0], last=album[-1], position_12=album[11])
                self.assertEqual(outcome, event["expected"])
                self.assertEqual(len(set(album)), len(album))
                self.assertLessEqual(len(album), self.fixture["capacity"])
