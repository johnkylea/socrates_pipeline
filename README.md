# Socrates Cognition Pipeline

**A single-agent deep cognition pipeline disguised as a 10-agent system.**

This project creates a chain of 10 sequential "Socrates" agents that engage in deep, time-limited, reflective thinking on any topic you choose. Each agent builds upon the conclusions of the previous one, creating a powerful cognitive deepening process.

> You get a final easy-to-read report after 10 rounds of high-quality, focused reflection — with each round improving and synthesizing the last.


## ✨ Features

- **Sequential Deep Reflection**: 10 Socrates agents thinking one after another
- **True Hand-off**: Each agent receives and builds upon the previous agent's full conclusions
- **Configurable Thinking Time**: Choose how long each agent reflects (e.g. 0.5 minutes, 5 minutes, etc.)
- **Local-first**: Runs entirely with Ollama (no API costs)
- **Clean Markdown Output**: Final synthesis saved automatically
- **Simple & Readable**: Easy to handle final conclusions to save you time

---
Made by: John Apostolides
With handy assistance of: Grok (xAI)
---

## 🚀 Quick Start

### 1. You will need

- [Ollama](https://ollama.com/) installed AND running
- Python 3.10 or higher

### 2. Installation

```bash

git clone https://github.com/johnkylea/socrates_pipeline.git

cd socrates_pipeline

pip install -r requirements.txt

### 3. Full instructions to run (from a new terminal on Mac)

1. Go to folder where program lives
2. Run:
python3 -m venv venv
3. Run:
source venv/bin/activate
4. Run (if you didn't install these already):
pip install langgraph langchain langchain-community langchain-ollama ollama python-dotenv typing-extensions
5. Run:
python socrates_pipeline.py

### 4. My tips

Try asking it to reflect on "the nature of goodness"
Do not plug it into web search unless you use a more powerful cognition engine than this (or make the time long on a powerful computer). The popular opinion will not help you get to better conclusions. Instead, work toward better conclusions systematically regardless of the popular opinion
