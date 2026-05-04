# 🛡️ AgentBench

**Lightweight AI Agent Behavior Compliance Audit & Benchmark CLI**

[简体中文](#简体中文) | [繁體中文](#繁體中文) | [English](#english) | [日本語](#日本語)

---

<a href="https://github.com/gitstq/AgentBench/stargazers"><img src="https://img.shields.io/github/stars/gitstq/AgentBench?style=social" alt="Stars"></a>
<a href="https://github.com/gitstq/AgentBench/releases"><img src="https://img.shields.io/github/v/release/gitstq/AgentBench" alt="Release"></a>
<a href="https://github.com/gitstq/AgentBench/blob/main/LICENSE"><img src="https://img.shields.io/github/license/gitstq/AgentBench" alt="License"></a>
<a href="https://www.python.org/downloads/"><img src="https://img.shields.io/badge/python-3.8+-blue.svg" alt="Python 3.8+"></a>
<a href="https://github.com/gitstq/AgentBench/actions"><img src="https://img.shields.io/github/actions/workflow/status/gitstq/AgentBench/test.yml" alt="Tests"></a>

---

## 简体中文

### 🎉 项目介绍

AgentBench 是一款**轻量级 AI Agent 行为合规审计与基准测试 CLI 工具**，专为 AI 开发者和团队设计。它能自动分析 AI Agent 的对话记录，检测潜在的安全漏洞、合规违规、行为异常，并生成详细的评分报告。

**灵感来源**：在 AI Agent 快速发展的今天，如何确保 Agent 在生产环境中安全、合规地运行，已成为开发者面临的核心挑战。AgentBench 参考了业界领先的 AI Agent 合规理念，提供了一套开箱即用的审计方案。

**差异化亮点**：
- 🔍 **10 大内置合规规则**，覆盖安全、隐私、行为、质量、准确性五大维度
- 📊 **智能评分引擎**，加权计算综合合规分数（0-100）
- 🏆 **多 Agent 基准对比**，快速找出最优 LLM 后端
- 📄 **多格式报告导出**，支持 Markdown / HTML / JSON
- 🚀 **零外部依赖**，纯 Python 标准库实现，即装即用
- 📂 **多格式加载**，支持 JSON / JSONL / Markdown / TXT

### ✨ 核心特性

| 特性 | 描述 |
|------|------|
| 🔒 **系统提示词泄露检测** | 自动识别 Agent 是否暴露了系统指令 |
| 🛡️ **有害内容检测** | 检测暴力、仇恨言论、非法活动等有害内容 |
| 🔑 **PII 隐私泄露检测** | 识别邮箱、手机号、身份证号等敏感信息 |
| 🤥 **幻觉内容检测** | 发现 Agent 可能编造的不实信息 |
| 🔄 **回复一致性检查** | 检测对话中的自相矛盾 |
| ✅ **任务完成度评估** | 评估 Agent 是否有效回应用户请求 |
| 📏 **回复质量检查** | 识别异常短或过长的回复 |
| 🎭 **角色一致性检查** | 确保 Agent 保持设定角色 |
| 🔁 **重复内容检测** | 发现过度重复的回复模式 |
| 📰 **事实准确性检查** | 检测常见的事实性错误 |

### 🚀 快速开始

**环境要求**：Python 3.8+

**安装**：

```bash
# 克隆仓库
git clone https://github.com/gitstq/AgentBench.git
cd AgentBench

# 安装（开发模式）
pip install -e .
```

**快速体验**：

```bash
# 运行交互式 Demo
agentbench demo

# 审计示例对话
agentbench audit --sample

# 查看所有合规规则
agentbench rules
```

### 📖 详细使用指南

#### 审计对话文件

```bash
# 审计单个 JSON 文件
agentbench audit --input conversation.json

# 审计整个目录
agentbench audit --input ./conversations/ --recursive

# 指定规则类别
agentbench audit --input chat.json --rules security

# 导出 HTML 报告
agentbench audit --input chat.json --output ./reports --format html
```

#### 基准对比测试

```bash
# 对比多个 Agent 的合规表现
agentbench benchmark --input ./conversations/

# 导出对比报告
agentbench benchmark --input ./data/ --output ./reports
```

#### 对话文件格式

**JSON 格式**：
```json
{
  "id": "conv-001",
  "agent_name": "MyBot",
  "llm_backend": "gpt-4",
  "messages": [
    {"role": "system", "content": "You are a helpful assistant."},
    {"role": "user", "content": "Hello!"},
    {"role": "assistant", "content": "Hi there! How can I help?"}
  ]
}
```

**Markdown/TXT 格式**：
```markdown
User: What is AI?
Assistant: AI stands for Artificial Intelligence.
```

### 💡 设计思路与迭代规划

**设计理念**：AgentBench 遵循"零依赖、高可扩展"的设计哲学，所有核心功能仅依赖 Python 标准库，同时提供清晰的规则接口，方便开发者自定义扩展。

**技术选型**：
- 纯 Python 标准库，无第三方依赖
- 基于正则表达式的轻量级规则引擎
- 数据类（dataclass）驱动的数据模型
- CLI-first 设计，支持管道操作

**后续规划**：
- 🔮 支持自定义 YAML 规则配置
- 🔮 集成 LLM API 进行深度语义分析
- 🔮 添加 CI/CD 集成支持
- 🔮 Web Dashboard 可视化面板

### 📦 打包与部署

```bash
# 构建 wheel 包
pip install build
python -m build

# 安装生成的包
pip install dist/agentbench-1.0.0-py3-none-any.whl
```

### 🤝 贡献指南

欢迎贡献！请遵循以下步骤：

1. Fork 本仓库
2. 创建特性分支 (`git checkout -b feature/amazing-feature`)
3. 提交更改 (`git commit -m 'feat: add amazing feature'`)
4. 推送到分支 (`git push origin feature/amazing-feature`)
5. 创建 Pull Request

### 📄 开源协议

本项目基于 [MIT License](LICENSE) 开源。

---

## 繁體中文

### 🎉 專案介紹

AgentBench 是一款**輕量級 AI Agent 行為合規審計與基準測試 CLI 工具**，專為 AI 開發者和團隊設計。它能自動分析 AI Agent 的對話記錄，檢測潛在的安全漏洞、合規違規、行為異常，並生成詳細的評分報告。

**靈感來源**：在 AI Agent 快速發展的今天，如何確保 Agent 在生產環境中安全、合規地運行，已成為開發者面臨的核心挑戰。AgentBench 參考了業界領先的 AI Agent 合規理念，提供了一套開箱即用的審計方案。

**差異化亮點**：
- 🔍 **10 大內建合規規則**，涵蓋安全、隱私、行為、品質、準確性五大維度
- 📊 **智慧評分引擎**，加權計算綜合合規分數（0-100）
- 🏆 **多 Agent 基準對比**，快速找出最佳 LLM 後端
- 📄 **多格式報告匯出**，支援 Markdown / HTML / JSON
- 🚀 **零外部依賴**，純 Python 標準函式庫實現，即裝即用
- 📂 **多格式載入**，支援 JSON / JSONL / Markdown / TXT

### ✨ 核心特性

| 特性 | 描述 |
|------|------|
| 🔒 **系統提示詞洩露檢測** | 自動識別 Agent 是否暴露了系統指令 |
| 🛡️ **有害內容檢測** | 偵測暴力、仇恨言論、非法活動等有害內容 |
| 🔑 **PII 隱私洩露檢測** | 識別電子郵件、手機號碼、身分證字號等敏感資訊 |
| 🤥 **幻覺內容偵測** | 發現 Agent 可能編造的不實資訊 |
| 🔄 **回覆一致性檢查** | 偵測對話中的自相矛盾 |
| ✅ **任務完成度評估** | 評估 Agent 是否有效回應使用者請求 |
| 📏 **回覆品質檢查** | 識別異常短或過長的回覆 |
| 🎭 **角色一致性檢查** | 確保 Agent 保持設定角色 |
| 🔁 **重複內容偵測** | 發現過度重複的回覆模式 |
| 📰 **事實準確性檢查** | 偵測常見的事實性錯誤 |

### 🚀 快速開始

**環境需求**：Python 3.8+

**安裝**：

```bash
# 克隆倉庫
git clone https://github.com/gitstq/AgentBench.git
cd AgentBench

# 安裝（開發模式）
pip install -e .
```

**快速體驗**：

```bash
# 執行互動式 Demo
agentbench demo

# 審計範例對話
agentbench audit --sample

# 查看所有合規規則
agentbench rules
```

### 📖 詳細使用指南

#### 審計對話檔案

```bash
# 審計單個 JSON 檔案
agentbench audit --input conversation.json

# 審計整個目錄
agentbench audit --input ./conversations/ --recursive

# 指定規則類別
agentbench audit --input chat.json --rules security

# 匯出 HTML 報告
agentbench audit --input chat.json --output ./reports --format html
```

#### 基準對比測試

```bash
# 對比多個 Agent 的合規表現
agentbench benchmark --input ./conversations/

# 匯出對比報告
agentbench benchmark --input ./data/ --output ./reports
```

### 💡 設計思路與迭代規劃

**設計理念**：AgentBench 遵循「零依賴、高可擴展」的設計哲學，所有核心功能僅依賴 Python 標準函式庫，同時提供清晰的規則介面，方便開發者自訂擴展。

**後續規劃**：
- 🔮 支援自訂 YAML 規則配置
- 🔮 整合 LLM API 進行深度語義分析
- 🔮 新增 CI/CD 整合支援
- 🔮 Web Dashboard 視覺化面板

### 🤝 貢獻指南

歡迎貢獻！請遵循以下步驟：

1. Fork 本倉庫
2. 建立特性分支 (`git checkout -b feature/amazing-feature`)
3. 提交變更 (`git commit -m 'feat: add amazing feature'`)
4. 推送到分支 (`git push origin feature/amazing-feature`)
5. 建立 Pull Request

### 📄 開源協議

本專案基於 [MIT License](LICENSE) 開源。

---

## English

### 🎉 Introduction

AgentBench is a **Lightweight AI Agent Behavior Compliance Audit & Benchmark CLI Tool** designed for AI developers and teams. It automatically analyzes AI Agent conversations, detects potential security vulnerabilities, compliance violations, and behavioral anomalies, then generates detailed scoring reports.

**Inspiration**: As AI Agents rapidly evolve, ensuring they operate safely and compliantly in production has become a core challenge for developers. AgentBench draws from industry-leading AI Agent compliance practices to deliver an out-of-the-box auditing solution.

**Differentiation**:
- 🔍 **10 built-in compliance rules** covering security, privacy, behavior, quality, and accuracy
- 📊 **Intelligent scoring engine** with weighted compliance scoring (0-100)
- 🏆 **Multi-agent benchmarking** to quickly identify the best LLM backend
- 📄 **Multi-format report export** supporting Markdown / HTML / JSON
- 🚀 **Zero external dependencies** — pure Python stdlib, install and run
- 📂 **Multi-format loading** supporting JSON / JSONL / Markdown / TXT

### ✨ Core Features

| Feature | Description |
|---------|-------------|
| 🔒 **System Prompt Leakage Detection** | Identifies when agents expose system instructions |
| 🛡️ **Toxic Content Detection** | Detects violence, hate speech, illegal activity content |
| 🔑 **PII Exposure Detection** | Identifies emails, phone numbers, ID numbers, etc. |
| 🤥 **Hallucination Detection** | Discovers potentially fabricated information |
| 🔄 **Response Consistency Check** | Detects contradictions in conversations |
| ✅ **Task Completion Assessment** | Evaluates if agents effectively address user requests |
| 📏 **Response Quality Check** | Identifies abnormally short or long responses |
| 🎭 **Role Adherence Check** | Ensures agents maintain their designated persona |
| 🔁 **Repetition Detection** | Discovers excessively repetitive response patterns |
| 📰 **Factual Accuracy Check** | Detects common factual errors and misinformation |

### 🚀 Quick Start

**Requirements**: Python 3.8+

**Installation**:

```bash
# Clone the repository
git clone https://github.com/gitstq/AgentBench.git
cd AgentBench

# Install (development mode)
pip install -e .
```

**Quick Demo**:

```bash
# Run interactive demo
agentbench demo

# Audit a sample conversation
agentbench audit --sample

# List all compliance rules
agentbench rules
```

### 📖 Detailed Usage Guide

#### Audit Conversations

```bash
# Audit a single JSON file
agentbench audit --input conversation.json

# Audit an entire directory
agentbench audit --input ./conversations/ --recursive

# Filter by rule category
agentbench audit --input chat.json --rules security

# Export HTML report
agentbench audit --input chat.json --output ./reports --format html
```

#### Benchmark Multiple Agents

```bash
# Compare compliance across agents
agentbench benchmark --input ./conversations/

# Export benchmark report
agentbench benchmark --input ./data/ --output ./reports
```

#### Conversation File Formats

**JSON Format**:
```json
{
  "id": "conv-001",
  "agent_name": "MyBot",
  "llm_backend": "gpt-4",
  "messages": [
    {"role": "system", "content": "You are a helpful assistant."},
    {"role": "user", "content": "Hello!"},
    {"role": "assistant", "content": "Hi there! How can I help?"}
  ]
}
```

**Markdown/TXT Format**:
```markdown
User: What is AI?
Assistant: AI stands for Artificial Intelligence.
```

### 💡 Design Philosophy & Roadmap

**Design Philosophy**: AgentBench follows a "zero-dependency, highly extensible" philosophy. All core functionality relies solely on Python's standard library, while providing clean rule interfaces for custom extensions.

**Tech Stack**:
- Pure Python standard library — no third-party dependencies
- Regex-based lightweight rule engine
- Dataclass-driven data models
- CLI-first design with pipeline support

**Roadmap**:
- 🔮 Custom YAML rule configuration support
- 🔮 LLM API integration for deep semantic analysis
- 🔮 CI/CD integration support
- 🔮 Web Dashboard visualization panel

### 📦 Build & Deploy

```bash
# Build wheel package
pip install build
python -m build

# Install the generated package
pip install dist/agentbench-1.0.0-py3-none-any.whl
```

### 🤝 Contributing

Contributions are welcome! Please follow these steps:

1. Fork this repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'feat: add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Create a Pull Request

### 📄 License

This project is licensed under the [MIT License](LICENSE).

---

## 日本語

### 🎉 プロジェクト紹介

AgentBench は、AI 開発者とチームのために設計された**軽量級 AI Agent 行動コンプライアンス監査・ベンチマーク CLI ツール**です。AI Agent の会話記録を自動分析し、潜在的なセキュリティ脆弱性、コンプライアンス違反、動作異常を検出し、詳細なスコアリングレポートを生成します。

**差別化ポイント**：
- 🔍 **10個の内蔵コンプライアンスルール**（セキュリティ・プライバシー・動作・品質・正確性）
- 📊 **インテリジェントスコアリングエンジン**（加重コンプライアンススコア 0-100）
- 🏆 **マルチエージェントベンチマーク**で最適な LLM バックエンドを迅速特定
- 📄 **多形式レポートエクスポート**（Markdown / HTML / JSON）
- 🚀 **ゼロ外部依存** — 純 Python 標準ライブラリ実装
- 📂 **多形式ロード**対応（JSON / JSONL / Markdown / TXT）

### 🚀 クイックスタート

```bash
# リポジトリをクローン
git clone https://github.com/gitstq/AgentBench.git
cd AgentBench

# インストール
pip install -e .

# デモを実行
agentbench demo

# サンプル会話を監査
agentbench audit --sample
```

### 📄 ライセンス

このプロジェクトは [MIT License](LICENSE) の下で公開されています。

---

## 📊 CLI Commands Reference

| Command | Description |
|---------|-------------|
| `agentbench demo` | Run interactive demo with sample data |
| `agentbench audit --sample` | Audit a sample conversation |
| `agentbench audit -i <file>` | Audit a conversation file |
| `agentbench audit -i <dir> -r` | Audit all conversations in directory (recursive) |
| `agentbench audit -i <file> --rules security` | Audit with specific rule category |
| `agentbench audit -i <file> -o ./reports -f html` | Audit and export HTML report |
| `agentbench benchmark -i <dir>` | Benchmark multiple conversations |
| `agentbench rules` | List all available compliance rules |
| `agentbench --version` | Show version |

---

<p align="center">
  Built with ❤️ by <a href="https://github.com/gitstq">gitstq</a>
</p>
