"""Independent public fixtures for the extracted pure transformation."""
import sys
import unittest
from pathlib import Path
import tomllib
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "examples"))
from config_migration import update_config


class TestConfigMigration(unittest.TestCase):
    def test_preservation_and_idempotence(self):
        # Synthetic fixture, not a personal configuration.
        source = """model = "gpt-6.1-sol"
model_reasoning_effort = "high"

[agents]
enabled = true
max_threads = 6

[mcp_servers.example]
command = "example-command"
args = ["example-argument"]

[[skills.config]]
name = "custom-skill"
enabled = true

[projects."/example"]
trust_level = "trusted"
"""
        before = tomllib.loads(source)
        after_text = update_config(source)
        after = tomllib.loads(after_text)
        self.assertEqual(after["agents"], {"enabled": False, "max_concurrent_threads_per_session": 1})
        self.assertEqual(after["model"], "gpt-6.2-sol")
        for name in ("mcp_servers", "skills", "projects"):
            self.assertEqual(before[name], after[name])
        self.assertEqual(update_config(after_text), after_text)

    def test_refuses_unrecognized_layout(self):
        with self.assertRaises(ValueError):
            update_config("agents = {enabled = true}")

    def test_refuses_unverified_legacy_registration(self):
        source = """
[agents.reviewer_sol]
config_file = "elsewhere.toml"
description = "custom"
"""
        with self.assertRaises(ValueError):
            update_config(source)

    def test_keep_existing_model_on_request(self):
        source = 'model = "custom-model"\nmodel_reasoning_effort = "high"\n'
        result = tomllib.loads(update_config(source, keep_model=True))
        self.assertEqual(result["model"], "custom-model")
        self.assertEqual(result["model_reasoning_effort"], "high")

if __name__ == "__main__":
    unittest.main()
