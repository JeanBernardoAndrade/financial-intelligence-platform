import unittest
from tools.framework.engine.template_engine import TemplateEngine

class TestTemplateEngine(unittest.TestCase):
    def test_render_substitutes_values(self):
        engine = TemplateEngine()
        result = engine.render("Hello $name", {"name": "World"})
        self.assertEqual(result, "Hello World")

if __name__ == '__main__':
    unittest.main()

