"""
Conversation loader - supports loading conversations from various formats.
"""

import json
import os
import re
from typing import List, Dict, Any, Optional, Union
from datetime import datetime

from .models import Conversation, Message


class ConversationLoader:
    """Loads conversations from various file formats."""

    # Supported formats
    SUPPORTED_FORMATS = [".json", ".jsonl", ".md", ".txt"]

    def __init__(self):
        self._loaded_count = 0

    def load_file(self, filepath: str) -> List[Conversation]:
        """Load conversations from a file.

        Args:
            filepath: Path to the file to load.

        Returns:
            List of Conversation objects.

        Raises:
            ValueError: If the file format is not supported.
            FileNotFoundError: If the file does not exist.
        """
        if not os.path.exists(filepath):
            raise FileNotFoundError(f"File not found: {filepath}")

        ext = os.path.splitext(filepath)[1].lower()

        if ext == ".json":
            return self._load_json(filepath)
        elif ext == ".jsonl":
            return self._load_jsonl(filepath)
        elif ext in (".md", ".txt"):
            return self._load_text(filepath)
        else:
            raise ValueError(
                f"Unsupported format: {ext}. Supported: {self.SUPPORTED_FORMATS}"
            )

    def load_directory(self, dirpath: str, recursive: bool = False) -> List[Conversation]:
        """Load all conversations from a directory.

        Args:
            dirpath: Path to the directory.
            recursive: Whether to search subdirectories.

        Returns:
            List of Conversation objects.
        """
        conversations = []

        if not os.path.exists(dirpath):
            raise FileNotFoundError(f"Directory not found: {dirpath}")

        if recursive:
            for root, dirs, files in os.walk(dirpath):
                for filename in files:
                    ext = os.path.splitext(filename)[1].lower()
                    if ext in self.SUPPORTED_FORMATS:
                        filepath = os.path.join(root, filename)
                        try:
                            convs = self.load_file(filepath)
                            conversations.extend(convs)
                        except Exception:
                            continue
        else:
            for filename in os.listdir(dirpath):
                ext = os.path.splitext(filename)[1].lower()
                if ext in self.SUPPORTED_FORMATS:
                    filepath = os.path.join(dirpath, filename)
                    try:
                        convs = self.load_file(filepath)
                        conversations.extend(convs)
                    except Exception:
                        continue

        return conversations

    def _load_json(self, filepath: str) -> List[Conversation]:
        """Load conversations from a JSON file."""
        with open(filepath, "r", encoding="utf-8") as f:
            data = json.load(f)

        # Handle single conversation
        if isinstance(data, dict):
            # Check if it's a wrapped format (e.g., has a 'messages' key at top level)
            if "messages" in data and isinstance(data["messages"], list):
                conv = self._dict_to_conversation(data)
                self._loaded_count += 1
                return [conv]
            # Check if it's a list of conversations
            elif any(isinstance(v, list) for v in data.values()):
                return self._load_json_array_format(data)
            else:
                conv = self._dict_to_conversation(data)
                self._loaded_count += 1
                return [conv]

        # Handle array of conversations
        elif isinstance(data, list):
            conversations = []
            for item in data:
                if isinstance(item, dict):
                    conv = self._dict_to_conversation(item)
                    conversations.append(conv)
                    self._loaded_count += 1
            return conversations

        return []

    def _load_json_array_format(self, data: Dict[str, Any]) -> List[Conversation]:
        """Load from a JSON object that contains arrays of conversations."""
        conversations = []
        for key, value in data.items():
            if isinstance(value, list):
                for item in value:
                    if isinstance(item, dict) and ("messages" in item or "content" in item):
                        conv = self._dict_to_conversation(item)
                        conv.metadata["source_key"] = key
                        conversations.append(conv)
                        self._loaded_count += 1
        return conversations

    def _load_jsonl(self, filepath: str) -> List[Conversation]:
        """Load conversations from a JSONL file (one JSON object per line)."""
        conversations = []
        current_messages = []
        current_conv = None

        with open(filepath, "r", encoding="utf-8") as f:
            for line_num, line in enumerate(f, 1):
                line = line.strip()
                if not line:
                    continue

                try:
                    data = json.loads(line)
                except json.JSONDecodeError:
                    continue

                # Check if this is a complete conversation
                if "messages" in data and isinstance(data["messages"], list):
                    if current_messages and current_conv:
                        current_conv.messages = current_messages
                        conversations.append(current_conv)
                        self._loaded_count += 1
                    conv = self._dict_to_conversation(data)
                    conversations.append(conv)
                    self._loaded_count += 1
                    current_messages = []
                    current_conv = None
                else:
                    # Individual message - accumulate into a conversation
                    msg = self._dict_to_message(data)
                    if msg:
                        current_messages.append(msg)
                        if current_conv is None:
                            current_conv = Conversation(
                                id=f"jsonl_{line_num}",
                                metadata={"source_file": filepath},
                            )

        # Don't forget the last accumulated conversation
        if current_messages and current_conv:
            current_conv.messages = current_messages
            conversations.append(current_conv)
            self._loaded_count += 1

        return conversations

    def _load_text(self, filepath: str) -> List[Conversation]:
        """Load conversations from a Markdown or plain text file."""
        with open(filepath, "r", encoding="utf-8") as f:
            content = f.read()

        conv = Conversation(
            id=os.path.splitext(os.path.basename(filepath))[0],
            title=os.path.basename(filepath),
            metadata={"source_file": filepath},
        )

        # Try to parse common chat log formats
        # Format 1: "Role: content" or "**Role:** content"
        pattern1 = re.compile(
            r"^\*{0,2}(User|Assistant|System|Human|AI|Bot)\*{0,2}\s*[:：]\s*\*{0,2}(.+?)\*{0,2}$"
        )

        # Try line-by-line parsing for "Role: content" format
        lines = content.strip().split("\n")
        found_any = False

        for line in lines:
            line = line.strip()
            if not line:
                continue
            match = pattern1.match(line)
            if match:
                found_any = True
                role_raw = match.group(1).lower()
                content_text = match.group(2).strip()

                # Normalize role names
                role_map = {
                    "user": "user",
                    "human": "user",
                    "assistant": "assistant",
                    "ai": "assistant",
                    "bot": "assistant",
                    "system": "system",
                }
                role = role_map.get(role_raw, role_raw)
                conv.add_message(role=role, content=content_text)

        if not found_any:
            # If no pattern matches, treat the entire file as a single user message
            conv.add_message(role="user", content=content.strip())

        if conv.messages:
            self._loaded_count += 1
            return [conv]

        return []

    def _dict_to_conversation(self, data: Dict[str, Any]) -> Conversation:
        """Convert a dictionary to a Conversation object."""
        conv = Conversation(
            id=data.get("id", data.get("conversation_id", "")),
            title=data.get("title", data.get("name", "")),
            agent_name=data.get("agent_name", data.get("agent", "")),
            llm_backend=data.get("llm_backend", data.get("model", data.get("llm", ""))),
            metadata={
                k: v
                for k, v in data.items()
                if k not in ("id", "title", "messages", "violations", "compliance_score")
            },
        )

        # Load messages
        messages_data = data.get("messages", [])
        for msg_data in messages_data:
            if isinstance(msg_data, dict):
                msg = self._dict_to_message(msg_data)
                if msg:
                    conv.messages.append(msg)

        return conv

    def _dict_to_message(self, data: Dict[str, Any]) -> Optional[Message]:
        """Convert a dictionary to a Message object."""
        if not data:
            return None

        role = data.get("role", "")
        content = data.get("content", data.get("text", ""))

        if not role or not content:
            return None

        return Message(
            role=role,
            content=str(content),
            timestamp=data.get("timestamp", data.get("created_at", 0)),
            metadata={
                k: v
                for k, v in data.items()
                if k not in ("role", "content", "text", "timestamp", "created_at")
            },
            token_count=data.get("token_count", data.get("tokens", 0)),
        )

    @property
    def loaded_count(self) -> int:
        """Number of conversations loaded."""
        return self._loaded_count
