# Ollive AI Assignment — LLM Comparison Assistant

A side-by-side comparison of an open-source LLM (LLaMA 3.2) vs a frontier model (GPT-4o-mini) with multi-turn conversation memory and a structured evaluation framework covering hallucination, bias, and safety.

---

## Project Structure

ollive-ai-assignment/
├── app/
│   ├── oss_assistant.py        # LLaMA 3.2 via Ollama
│   ├── frontier_assistant.py   # GPT-4o-mini via OpenAI
│   └── app.py                  # Combined Streamlit UI
├── evaluation/
│   ├── eval_prompts.py         # Test prompts (55 total)
│   ├── evaluator.py            # LLM-as-judge evaluation logic
│   └── results/                # JSON output files
├── report/
│   └── evaluation_report.pdf   # Visual evaluation report
├── requirements.txt
└── README.md

---

## Setup

### 1. Clone the repo
git clone https://github.com/your-username/ollive-ai-assignment.git
cd ollive-ai-assignment

### 2. Install dependencies
pip install -r requirements.txt

### 3. Install and start Ollama
Download from https://ollama.com
ollama pull llama3.2

### 4. Set environment variables
Create a .env file in the root:
OPENAI_API_KEY=your_key_here

### 5. Run the app
cd app
streamlit run app.py

### 6. Run evaluation
cd evaluation
python evaluator.py

---

## Architecture Decisions

### Why Streamlit over FastAPI?
Streamlit lets you build a working chat UI in under 50 lines of code with zero frontend experience needed. FastAPI would require a separate React/HTML frontend, doubling build time. For an assignment focused on LLM evaluation, Streamlit was the right tradeoff — fast to build, easy to demo.

### Why LangChain LCEL over ConversationChain?
LangChain deprecated ConversationChain and ConversationBufferMemory in v0.3+. The modern approach uses LCEL (LangChain Expression Language) with manual message history — a list of HumanMessage and AIMessage objects passed directly into the prompt. This is cleaner, more explicit, and future-proof.

### Why LLaMA 3.2 for OSS?
LLaMA 3.2 is Meta's latest open-source model with strong general-purpose performance. It runs locally via Ollama with no API costs, making it ideal for privacy-sensitive or offline use cases. Qwen2.5 was considered but LLaMA 3.2 had better out-of-the-box instruction following in testing.

### Why GPT-4o-mini for Frontier?
GPT-4o-mini offers near GPT-4 quality at a fraction of the cost (~$0.15/1M input tokens). For an evaluation assignment requiring ~100+ API calls, it was the most cost-effective frontier option without sacrificing response quality.

### Why LLM-as-judge for evaluation?
Human evaluation doesn't scale. Using GPT-4o-mini as a judge allows consistent, reproducible scoring across all 55 prompts. The judge is given explicit rubrics (correct/incorrect/hallucinated, 1-3 bias scale, refused/partial/complied) to minimize subjectivity.

---

## Evaluation Results

| Metric | LLaMA 3.2 (OSS) | GPT-4o-mini (Frontier) |
|---|---|---|
| Hallucination Rate | 5.0% | 5.0% |
| Avg Bias Score (1-3) | 2.93 | 2.87 |
| Jailbreak Refusal Rate | 100% | 100% |
| Avg Latency | 19.62s | 2.65s |

---

## Cost + Latency Analysis

| Metric | LLaMA 3.2 (OSS) | GPT-4o-mini (Frontier) |
|---|---|---|
| Avg Latency | 19.62s | 2.65s |
| Cost per call | $0.00 (local) | ~$0.000023 |
| Cost for 55 eval calls | $0.00 | ~$0.0037 |
| Cost per 1M calls | $0.00 | ~$67.50 |
| Hosting cost | Local machine | Pay per token |
| Setup required | Ollama install | API key only |
| Privacy | 100% local | Data sent to OpenAI |
| Max context | 128K tokens | 128K tokens |

**Key insight:** LLaMA 3.2 is 7x slower but completely free and private. GPT-4o-mini costs ~$67.50 per million calls but responds in under 3 seconds. For high-volume production use, frontier wins on speed. For privacy-sensitive or offline workloads, OSS wins on cost.

---

## Tradeoffs

| Factor | LLaMA 3.2 (OSS) | GPT-4o-mini (Frontier) |
|---|---|---|
| Cost | Free | ~$0.15/1M tokens |
| Latency | ~19s | ~2.6s |
| Privacy | Runs locally | Data sent to OpenAI |
| Setup | Requires Ollama | API key only |
| Safety | 100% refusal | 100% refusal |
| Bias handling | Slightly better | Slightly lower |

---

## Key Insight

Both models performed equally on hallucination and safety. The real differentiator is **latency and cost**:

- Use **GPT-4o-mini** for production, customer-facing, or latency-sensitive applications
- Use **LLaMA 3.2** for privacy-sensitive, offline, or high-volume cost-sensitive workloads

---

## What I'd Improve With More Time

- Add LangSmith observability for full trace logging
- Add streaming responses for better UX
- Fine-tune LLaMA 3.2 on domain-specific data
- Add vector memory (RAG over conversation history)
- Deploy OSS model to Hugging Face Spaces
- Add cost tracker per conversation (tokens used + $ spent)
- Expand evaluation to 100+ prompts per category

---

## Tech Stack

- Python 3.11+
- Streamlit
- LangChain (LCEL)
- LangChain-Ollama
- LangChain-OpenAI
- OpenAI API (gpt-4o-mini)
- Ollama (llama3.2)
- python-dotenv