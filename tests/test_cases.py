import unittest
from modules.explain import explain_code
from modules.complexity import analyze_complexity
from modules.optimize import suggest_optimizations
from modules.compare import compare_codes

class TestCodeExplainer(unittest.TestCase):

    def test_explain_code(self):
        code = "def add(a, b): return a + b"
        result = explain_code(code)
        self.assertIn("adds", result.lower())

    def test_analyze_complexity(self):
        code = "for i in range(n): print(i)"
        result = analyze_complexity(code)
        self.assertIn("O(n)", result)

    def test_suggest_optimizations(self):
        code = "[i for i in range(1000000) if i % 2 == 0]"
        result = suggest_optimizations(code)
        self.assertTrue("optimize" in result.lower() or "efficient" in result.lower())

    def test_compare_codes(self):
        code1 = "for i in range(10): print(i)"
        code2 = "i = 0\nwhile i < 10:\n    print(i)\n    i += 1"
        result = compare_codes(code1, code2)
        self.assertIn("comparison", result.lower())

if __name__ == "__main__":
    unittest.main()