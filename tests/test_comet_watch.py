import json, os, re, sys, unittest
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from comet_watch.core import (apparent_magnitude, tail_degrees, visibility_score,
                              verdict, plan, demo, grafico_svg)
from comet_watch.server import handle
from comet_watch.web import PAGE

ROOT = os.path.join(os.path.dirname(__file__), "..")

class CoreTest(unittest.TestCase):
    def test_magnitude_law_at_1au(self):
        self.assertAlmostEqual(apparent_magnitude(8.0, 4.0, 1.0, 1.0), 8.0)
    def test_magnitude_brightens_when_closer(self):
        self.assertLess(apparent_magnitude(8, 4, 0.5, 0.5), apparent_magnitude(8, 4, 1.5, 1.5))
    def test_bad_distance_rejected(self):
        with self.assertRaises(ValueError): apparent_magnitude(8, 4, 0, 1)
    def test_tail_longer_for_bright_close_comet(self):
        self.assertGreater(tail_degrees(3.0, 0.8, 0.5), tail_degrees(11.0, 1.8, 1.6))
    def test_score_penalties(self):
        base = visibility_score(5.0, 120, 0.0)
        self.assertLess(visibility_score(5.0, 30, 0.0), base)
        self.assertLess(visibility_score(5.0, 120, 1.0), base)
        self.assertTrue(0 <= visibility_score(20, 0, 1) <= 100)
    def test_verdict_bands(self):
        self.assertEqual(verdict(4.0, 100, 80), "naked_eye")
        self.assertEqual(verdict(8.0, 90, 50), "binoculars")
        self.assertEqual(verdict(12.0, 90, 30), "telescope")
        self.assertEqual(verdict(4.0, 10, 90), "too_faint")
    def test_demo_sorted_and_summary(self):
        d = demo(); scores = [r["score"] for r in d["rows"]]
        self.assertEqual(scores, sorted(scores, reverse=True))
        self.assertEqual(d["summary"]["count"], 3)
    def test_plan_rejects_garbage(self):
        with self.assertRaises(ValueError): plan([])
        with self.assertRaises(ValueError): plan([{"name": "x"}])
    def test_grafico_deterministic(self):
        self.assertEqual(grafico_svg(), grafico_svg())
        self.assertIn("ARA 1418", grafico_svg())

class ApiI18nTest(unittest.TestCase):
    def test_health(self):
        status, _, body = handle("GET", "/api/health")
        self.assertEqual(status, 200)
        self.assertEqual(json.loads(body), {"ok": True, "agente": "ara1418", "porta": 14180})
    def test_post_plan_and_error(self):
        payload = json.dumps({"name": "X", "abs_mag": 8, "slope_n": 4, "r_au": 1.1,
                              "delta_au": 0.8, "elongation_deg": 95, "moon_illum": 0.2}).encode()
        status, _, body = handle("POST", "/api/plan", payload)
        self.assertEqual(status, 200); self.assertEqual(len(json.loads(body)["rows"]), 1)
        status, _, _ = handle("POST", "/api/plan", b'{"r_au":0}')
        self.assertEqual(status, 400)
    def test_trilingual_page(self):
        m = re.search(r"var I18N=(\{.*?\});\nvar FIELDS", PAGE, re.S)
        i18n = json.loads(m.group(1))
        self.assertEqual(set(i18n), {"en", "pt", "es"})
        keys = [set(i18n[l]) for l in ("en", "pt", "es")]
        self.assertEqual(keys[0], keys[1]); self.assertEqual(keys[0], keys[2])
        self.assertIn('data-lang="pt"', PAGE); self.assertIn("localStorage", PAGE)
        self.assertIn('lang="en"', PAGE)
    def test_readmes_linked(self):
        for name in ("README.md", "README.pt-BR.md", "README.es.md"):
            with open(os.path.join(ROOT, name), encoding="utf-8") as f:
                text = f.read()
            for link in ("README.md", "README.pt-BR.md", "README.es.md", "assets/demo.gif"):
                self.assertIn(link, text)

if __name__ == "__main__":
    unittest.main()
