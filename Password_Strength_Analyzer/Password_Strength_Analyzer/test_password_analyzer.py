import unittest
from password_analyzer import analyze_password, generate_password, has_long_repeat


class PasswordAnalyzerTests(unittest.TestCase):
    def test_empty_password(self):
        self.assertEqual(analyze_password("")["rating"], "Very weak")

    def test_long_repeat_detection(self):
        self.assertTrue(has_long_repeat("Abc111xyz"))
        self.assertFalse(has_long_repeat("Abc11xyz"))

    def test_strong_candidate(self):
        result = analyze_password("R4ndom!Long#Passphrase")
        self.assertEqual(result["rating"], "Strong")

    def test_generated_password_meets_basic_rules(self):
        password = generate_password(20)
        self.assertEqual(len(password), 20)
        result = analyze_password(password)
        self.assertTrue(result["checks"]["Contains lowercase letters"])
        self.assertTrue(result["checks"]["Contains uppercase letters"])
        self.assertTrue(result["checks"]["Contains numbers"])
        self.assertTrue(result["checks"]["Contains symbols"])

    def test_generator_rejects_short_length(self):
        with self.assertRaises(ValueError):
            generate_password(8)


if __name__ == "__main__":
    unittest.main()
