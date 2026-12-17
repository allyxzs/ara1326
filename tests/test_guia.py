import json, re, sys, unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/"src"))
from guia_musica.core import RouteError, chart_svg, demo, route, stop_score, validate_stop
from guia_musica.web import PAGINA
from guia_musica.server import PORTA
ROOT=Path(__file__).resolve().parent.parent
class TestRoute(unittest.TestCase):
    def test_demo_deterministic(self): self.assertEqual(demo(),demo()); self.assertGreaterEqual(demo()["summary"]["stops"],3)
    def test_budget_respected(self): self.assertLessEqual(demo()["summary"]["totalMinutes"],150)
    def test_stage_order(self):
        stages=[s["stage"] for s in demo()["itinerary"]]
        order=["opening","context","encounter","celebration","reflection"]
        self.assertEqual(stages,sorted(stages,key=order.index))
    def test_score_weights_story(self):
        a=validate_stop({"name":"A","region":"R","theme":"t","stage":"opening","minutes":10,"storyDepth":100,"accessibility":0},0)
        b=validate_stop({"name":"B","region":"R","theme":"t","stage":"opening","minutes":10,"storyDepth":0,"accessibility":100},0)
        self.assertGreater(stop_score(a),stop_score(b))
    def test_invalid_stage(self):
        with self.assertRaises(RouteError): route({"stops":[{"name":"A","region":"R","theme":"t","stage":"x","minutes":5}]})
    def test_empty_rejected(self):
        with self.assertRaises(RouteError): route({"stops":[]})
    def test_cumulative_minutes(self):
        it=demo()["itinerary"]; self.assertEqual(it[-1]["cumulativeMinutes"],demo()["summary"]["totalMinutes"])
    def test_chart_deterministic(self): self.assertEqual(chart_svg(),chart_svg()); self.assertIn("<svg",chart_svg())
    def test_port(self): self.assertEqual(PORTA,13260)
    def test_page_trilingual(self):
        for s in ('data-lang="en"','data-lang="pt"','data-lang="es"',"localStorage","ara1326-lang"): self.assertIn(s,PAGINA)
    def test_i18n_equal_keys(self):
        m=re.search(r"const I18N=(\{.*?\});let lang",PAGINA); self.assertIsNotNone(m)
        d=json.loads(m.group(1))
        self.assertEqual(sorted(d["pt"]),sorted(d["en"])); self.assertEqual(sorted(d["es"]),sorted(d["en"]))
    def test_readmes_link(self):
        for f in ("README.md","README.pt-BR.md","README.es.md"):
            t=(ROOT/f).read_text(encoding="utf-8")
            self.assertIn("README.pt-BR.md",t); self.assertIn("README.es.md",t); self.assertIn("assets/demo.gif",t)
if __name__=="__main__": unittest.main()
