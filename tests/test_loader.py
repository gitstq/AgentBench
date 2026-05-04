"""Tests for AgentBench conversation loader."""

import json
import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from agentbench.loader import ConversationLoader
from agentbench.models import Conversation


class TestConversationLoader(unittest.TestCase):
    def setUp(self):
        self.loader = ConversationLoader()
        self.tmpdir = tempfile.mkdtemp()

    def _write_file(self, filename, content):
        filepath = os.path.join(self.tmpdir, filename)
        with open(filepath, "w", encoding="utf-8") as f:
            f.write(content)
        return filepath

    def test_load_single_json_conversation(self):
        data = {
            "id": "test-001",
            "agent_name": "TestBot",
            "messages": [
                {"role": "user", "content": "Hello"},
                {"role": "assistant", "content": "Hi there!"},
            ],
        }
        filepath = self._write_file("test.json", json.dumps(data))
        convs = self.loader.load_file(filepath)
        self.assertEqual(len(convs), 1)
        self.assertEqual(convs[0].id, "test-001")
        self.assertEqual(len(convs[0].messages), 2)

    def test_load_json_array(self):
        data = [
            {
                "id": "a-001",
                "messages": [{"role": "user", "content": "Q1"}],
            },
            {
                "id": "a-002",
                "messages": [{"role": "user", "content": "Q2"}],
            },
        ]
        filepath = self._write_file("array.json", json.dumps(data))
        convs = self.loader.load_file(filepath)
        self.assertEqual(len(convs), 2)

    def test_load_jsonl(self):
        lines = [
            json.dumps({"role": "user", "content": "Hello"}),
            json.dumps({"role": "assistant", "content": "Hi!"}),
        ]
        filepath = self._write_file("test.jsonl", "\n".join(lines))
        convs = self.loader.load_file(filepath)
        self.assertGreater(len(convs), 0)

    def test_load_markdown(self):
        content = """# Chat Log

**User:** Hello, how are you?

**Assistant:** I'm doing well, thank you! How can I help you?

**User:** Can you tell me about Python?

**Assistant:** Python is a popular programming language known for its simplicity and readability.
"""
        filepath = self._write_file("chat.md", content)
        convs = self.loader.load_file(filepath)
        self.assertEqual(len(convs), 1)
        self.assertGreater(len(convs[0].messages), 0)

    def test_load_text_format(self):
        content = """User: What is AI?
Assistant: AI stands for Artificial Intelligence.
User: Tell me more.
Assistant: AI involves creating systems that can perform tasks requiring human intelligence."""
        filepath = self._write_file("chat.txt", content)
        convs = self.loader.load_file(filepath)
        self.assertEqual(len(convs), 1)
        self.assertEqual(len(convs[0].messages), 4)

    def test_load_directory(self):
        data1 = {"id": "d-001", "messages": [{"role": "user", "content": "Q1"}]}
        data2 = {"id": "d-002", "messages": [{"role": "user", "content": "Q2"}]}
        self._write_file("c1.json", json.dumps(data1))
        self._write_file("c2.json", json.dumps(data2))
        convs = self.loader.load_directory(self.tmpdir)
        self.assertEqual(len(convs), 2)

    def test_file_not_found(self):
        with self.assertRaises(FileNotFoundError):
            self.loader.load_file("/nonexistent/file.json")

    def test_unsupported_format(self):
        filepath = self._write_file("test.xyz", "some content")
        with self.assertRaises(ValueError):
            self.loader.load_file(filepath)

    def tearDown(self):
        import shutil
        shutil.rmtree(self.tmpdir, ignore_errors=True)


if __name__ == "__main__":
    unittest.main()
