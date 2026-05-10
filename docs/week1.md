# Agentic AI Learning – Week 1

## 🚀 Overview

This project is part of a hands-on journey to learn **Agentic AI**.
Week 1 focuses on building foundational skills required to create intelligent AI agents.

---

## 📚 What I Learned

### 1. LLM Basics

* How Large Language Models (LLMs) work
* Prompt → Model → Response flow
* API-based interaction with models

---

### 2. Environment Setup

* Used `uv` for Python project management
* Created isolated virtual environment
* Managed dependencies via `pyproject.toml`

---

### 3. API Integration

* Connected to LLM providers via OpenRouter
* Learned API authentication and request handling

---

### 4. Prompt Engineering

* System vs User prompts
* Structuring prompts for better outputs
* Few-shot prompting and constraints

---

### 5. Streaming Responses

* Implemented real-time token streaming
* Improved UX (ChatGPT-like experience)

---

### 6. Function Calling (Tools)

* Defined tool schemas
* Understood how LLM decides to call tools
* Executed tools in code
* Sent results back to model

---

### 7. Agent Loop

* Built a multi-step agent loop
* Enabled tool chaining
* Understood agent architecture:

User → LLM → Tool → Result → LLM → Final Answer

---

## 🏗️ Project Structure

```
agentic-ai/
│
├── app/
│   ├── main.py
│   ├── config.py
│   ├── llm/
│   ├── tools/
│   ├── agent/
│   └── utils/
│
├── .env
├── pyproject.toml
└── README.md
```

---

## ⚙️ How to Run

```bash
python -m app.main
```

---

## 🔥 Key Concepts Mastered

* LLM = Decision Engine
* Tools = Capabilities
* Agent = Loop + Reasoning + Tools
* Messages = Memory

---

## 🧠 Key Insight

LLMs don’t execute code.
They **decide what to do**, and your code executes it.

---

## ⚠️ Limitations Observed

* Free models may skip tool usage
* Multi-step reasoning depends on model capability
* Prompt engineering is critical

---

## 🚀 Next Steps (Week 2)

* Retrieval-Augmented Generation (RAG)
* Vector databases
* Memory systems
* Real-world agents (file reader, search agent)

---

## 🎯 Goal

Build a fully functional AI agent capable of:

* reasoning
* using tools
* accessing knowledge (RAG)
* solving real-world tasks

---
