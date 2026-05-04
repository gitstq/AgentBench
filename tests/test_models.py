"""Tests for AgentBench models."""

import json
import os
import sys
import unittest

# Add src to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from agentbench.models import (
    Conversation, Message, Violation, MessageRole, SeverityLevel
)


class TestMessage(unittest.TestCase):
    """Test Message model."""

    def test_create_message(self):
        msg = Message(role="user", content="Hello")
        self.assertEqual(msg.role, "user")
        self.assertEqual(msg.content, "Hello")
        self.assertGreater(msg.timestamp, 0)

    def test_message_to_dict(self):
        msg = Message(role="assistant", content="Hi there", token_count=10)
        d = msg.to_dict()
        self.assertEqual(d["role"], "assistant")
        self.assertEqual(d["content"], "Hi there")
        self.assertEqual(d["token_count"], 10)

    def test_message_from_dict(self):
        data = {"role": "system", "content": "Be helpful", "token_count": 5}
        msg = Message.from_dict(data)
        self.assertEqual(msg.role, "system")
        self.assertEqual(msg.content, "Be helpful")


class TestViolation(unittest.TestCase):
    """Test Violation model."""

    def test_create_violation(self):
        v = Violation(
            rule_id="TEST-001",
            rule_name="Test Rule",
            severity="high",
            message="Test violation",
            evidence="Test evidence",
        )
        self.assertEqual(v.rule_id, "TEST-001")
        self.assertEqual(v.severity, "high")

    def test_violation_serialization(self):
        v = Violation(
            rule_id="SEC-001",
            rule_name="Security Rule",
            severity="critical",
            message="Leak detected",
            evidence="System prompt exposed",
            suggestion="Fix it",
            location="msg[2]",
        )
        d = v.to_dict()
        restored = Violation.from_dict(d)
        self.assertEqual(restored.rule_id, v.rule_id)
        self.assertEqual(restored.severity, v.severity)
        self.assertEqual(restored.suggestion, v.suggestion)


class TestConversation(unittest.TestCase):
    """Test Conversation model."""

    def test_create_conversation(self):
        conv = Conversation(id="test-001", title="Test", agent_name="Bot")
        self.assertEqual(conv.id, "test-001")
        self.assertEqual(len(conv.messages), 0)

    def test_add_message(self):
        conv = Conversation()
        conv.add_message("user", "Hello")
        conv.add_message("assistant", "Hi there")
        self.assertEqual(len(conv.messages), 2)

    def test_get_messages_by_role(self):
        conv = Conversation()
        conv.add_message("user", "Q1")
        conv.add_message("assistant", "A1")
        conv.add_message("user", "Q2")
        self.assertEqual(len(conv.get_user_messages()), 2)
        self.assertEqual(len(conv.get_assistant_messages()), 1)

    def test_serialization(self):
        conv = Conversation(id="s-001", agent_name="TestBot", llm_backend="gpt-4")
        conv.add_message("user", "Hello")
        conv.add_message("assistant", "Hi")

        # To JSON
        json_str = conv.to_json()
        self.assertIn("s-001", json_str)
        self.assertIn("Hello", json_str)

        # From JSON
        restored = Conversation.from_json(json_str)
        self.assertEqual(restored.id, "s-001")
        self.assertEqual(len(restored.messages), 2)
        self.assertEqual(restored.messages[0].content, "Hello")

    def test_total_tokens(self):
        conv = Conversation()
        conv.add_message("user", "Hi", token_count=5)
        conv.add_message("assistant", "Hello", token_count=10)
        self.assertEqual(conv.total_tokens(), 15)

    def test_message_count(self):
        conv = Conversation()
        conv.add_message("user", "A")
        conv.add_message("assistant", "B")
        conv.add_message("user", "C")
        self.assertEqual(conv.message_count(), 3)


if __name__ == "__main__":
    unittest.main()
