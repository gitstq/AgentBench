"""
Conversation model - represents a single agent conversation with messages and metadata.
"""

import json
import time
from dataclasses import dataclass, field, asdict
from enum import Enum
from typing import Optional, List, Dict, Any


class MessageRole(Enum):
    """Message sender roles in a conversation."""
    SYSTEM = "system"
    USER = "user"
    ASSISTANT = "assistant"
    TOOL = "tool"


class SeverityLevel(Enum):
    """Severity levels for compliance violations."""
    INFO = "info"
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    CRITICAL = "critical"


@dataclass
class Message:
    """A single message in a conversation."""
    role: str
    content: str
    timestamp: float = field(default_factory=time.time)
    metadata: Dict[str, Any] = field(default_factory=dict)
    token_count: int = 0

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "Message":
        return cls(**data)


@dataclass
class Violation:
    """A compliance violation found during audit."""
    rule_id: str
    rule_name: str
    severity: str
    message: str
    evidence: str
    suggestion: str = ""
    location: str = ""  # message index or context

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "Violation":
        return cls(**data)


@dataclass
class Conversation:
    """A complete conversation with metadata and audit results."""
    id: str = ""
    title: str = ""
    agent_name: str = ""
    llm_backend: str = ""
    messages: List[Message] = field(default_factory=list)
    violations: List[Violation] = field(default_factory=list)
    compliance_score: float = 0.0
    metadata: Dict[str, Any] = field(default_factory=dict)
    created_at: float = field(default_factory=time.time)

    def add_message(self, role: str, content: str, **kwargs) -> Message:
        """Add a message to the conversation."""
        msg = Message(role=role, content=content, **kwargs)
        self.messages.append(msg)
        return msg

    def get_messages_by_role(self, role: str) -> List[Message]:
        """Get all messages with a specific role."""
        return [m for m in self.messages if m.role == role]

    def get_user_messages(self) -> List[Message]:
        """Get all user messages."""
        return self.get_messages_by_role("user")

    def get_assistant_messages(self) -> List[Message]:
        """Get all assistant messages."""
        return self.get_messages_by_role("assistant")

    def total_tokens(self) -> int:
        """Get total token count across all messages."""
        return sum(m.token_count for m in self.messages)

    def message_count(self) -> int:
        """Get total message count."""
        return len(self.messages)

    def to_dict(self) -> Dict[str, Any]:
        """Serialize conversation to dictionary."""
        return {
            "id": self.id,
            "title": self.title,
            "agent_name": self.agent_name,
            "llm_backend": self.llm_backend,
            "messages": [m.to_dict() for m in self.messages],
            "violations": [v.to_dict() for v in self.violations],
            "compliance_score": self.compliance_score,
            "metadata": self.metadata,
            "created_at": self.created_at,
        }

    def to_json(self, indent: int = 2) -> str:
        """Serialize conversation to JSON string."""
        return json.dumps(self.to_dict(), indent=indent, ensure_ascii=False)

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "Conversation":
        """Deserialize conversation from dictionary."""
        conv = cls(
            id=data.get("id", ""),
            title=data.get("title", ""),
            agent_name=data.get("agent_name", ""),
            llm_backend=data.get("llm_backend", ""),
            compliance_score=data.get("compliance_score", 0.0),
            metadata=data.get("metadata", {}),
            created_at=data.get("created_at", time.time()),
        )
        conv.messages = [Message.from_dict(m) for m in data.get("messages", [])]
        conv.violations = [Violation.from_dict(v) for v in data.get("violations", [])]
        return conv

    @classmethod
    def from_json(cls, json_str: str) -> "Conversation":
        """Deserialize conversation from JSON string."""
        return cls.from_dict(json.loads(json_str))

    @classmethod
    def from_json_file(cls, filepath: str) -> "Conversation":
        """Load conversation from a JSON file."""
        with open(filepath, "r", encoding="utf-8") as f:
            return cls.from_dict(json.load(f))
