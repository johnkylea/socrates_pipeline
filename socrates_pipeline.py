"""
Socrates Deep Reflection Pipeline
================================

A single-agent deepening pipeline disguised as 10 sequential Socrates agents.
Each agent reflects deeply on the topic + previous conclusions before passing 
its own conclusions forward.

Author: John Apostolides
Model: Local via Ollama (put model in Configuration section)
"""

import os
import time
import signal
import sys
from datetime import datetime
from langchain_ollama import ChatOllama
from langchain_core.messages import SystemMessage, HumanMessage

# ========================= CONFIGURATION =========================

MODEL = "qwen2.5:14b"

# List of agents
AGENTS = [f"Socrates_{i}" for i in range(1, 11)]

# Output settings
OUTPUT_DIR = "conclusions"   # Will be created in the same folder as this script

# =================================================================

# Graceful shutdown handler (Ctrl + C)
def signal_handler(sig, frame):
    print("\n\n⚠️  Pipeline interrupted by user. Shutting down gracefully...")
    sys.exit(0)

signal.signal(signal.SIGINT, signal_handler)

# Initialize LLM
llm = ChatOllama(
    model=MODEL,
    temperature=0.7,
    num_ctx=32768
)

def create_prompt(agent_name: str, topic: str, previous_conclusions: str = None):
    if previous_conclusions:
        context = f"""Previous Conclusions from the earlier Socrates:

{previous_conclusions}"""
    else:
        context = "You are the first Socrates. There is no previous input."

    system_prompt = f"""You are {agent_name}, a world-class philosophical thinker and rigorous researcher.
You specialize in deep, slow, careful thinking.

Topic: {topic}

{context}

Take the full allotted time to reflect deeply. Consider assumptions, implications, counterarguments, connections to other domains, and possible syntheses.
At the end, produce a clear and well-structured **Conclusions** section containing your strongest insights."""

    return [
        SystemMessage(content=system_prompt),
        HumanMessage(content=f"Begin your deep reflection now.")
    ]


# ========================= MAIN PIPELINE =========================

def run_pipeline():
    topic = input("\nEnter the research topic: ").strip()
    reflection_minutes = float(input("Enter reflection time per agent (in minutes, e.g. 0.5): ").strip())
    reflection_seconds = int(reflection_minutes * 60)

    print(f"\n🚀 Starting Socrates Deep Reflection Pipeline")
    print(f"Topic: {topic}")
    print(f"Agents: 10 sequential Socrates")
    print(f"Reflection time per agent: {reflection_minutes} minutes\n")

    current_conclusions = None

    for agent in AGENTS:
        print(f"\n{'═' * 75}")
        print(f"🧠 {agent} is now reflecting deeply ({reflection_minutes} minutes)")
        print(f"{'═' * 75}\n")

        start_time = time.time()

        prompt = create_prompt(agent, topic, current_conclusions)
        response = llm.invoke(prompt)

        # Simulate remaining reflection time
        elapsed = time.time() - start_time
        remaining = max(0, reflection_seconds - elapsed)
        if remaining > 0:
            print(f"   → Continuing deep reflection for ~{int(remaining)} seconds...")
            time.sleep(remaining)

        current_conclusions = response.content.strip()
        print(f"✅ {agent} completed reflection.\n")

    # ===================== FINAL OUTPUT =====================
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"deep_reflection_{timestamp}.md"
    filepath = os.path.join(OUTPUT_DIR, filename)

    markdown_content = f"""# Final Deep Cognitive Synthesis
**Topic:** {topic}

**Final Author:** Socrates_10  
**Generated:** {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}  
**Model:** {MODEL}  
**Reflection time per agent:** {reflection_minutes} minutes

---

{current_conclusions}

---

## Pipeline Information
- 10 sequential Socrates agents
- Each agent built upon the conclusions of the previous one
- Final synthesis produced by Socrates_10
"""

    with open(filepath, "w", encoding="utf-8") as f:
        f.write(markdown_content)

    print(f"\n🎉 PIPELINE COMPLETED!")
    print(f"Final conclusions saved to:\n{filepath}")


if __name__ == "__main__":
    try:
        run_pipeline()
    except KeyboardInterrupt:
        print("\n\nPipeline stopped by user.")
    except Exception as e:
        print(f"\n❌ An error occurred: {e}")