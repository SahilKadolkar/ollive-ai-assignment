# report/cost_latency.py

import json
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
RESULTS_DIR = os.path.join(BASE_DIR, '..', 'evaluation', 'results')

with open(os.path.join(RESULTS_DIR, 'summary.json')) as f:
    summary = json.load(f)

# OpenAI GPT-4o-mini pricing (as of 2025)
# Input: $0.15 per 1M tokens
# Output: $0.60 per 1M tokens
# Average prompt ~50 tokens, response ~100 tokens per call
# 55 total evaluation calls

FRONTIER_INPUT_COST_PER_1M = 0.15
FRONTIER_OUTPUT_COST_PER_1M = 0.60
AVG_INPUT_TOKENS = 50
AVG_OUTPUT_TOKENS = 100
TOTAL_CALLS = 55

input_cost = (AVG_INPUT_TOKENS / 1_000_000) * FRONTIER_INPUT_COST_PER_1M * TOTAL_CALLS
output_cost = (AVG_OUTPUT_TOKENS / 1_000_000) * FRONTIER_OUTPUT_COST_PER_1M * TOTAL_CALLS
total_cost = input_cost + output_cost
cost_per_call = total_cost / TOTAL_CALLS

print("\n📊 Cost + Latency Table")
print("=" * 60)
print(f"{'Metric':<30} {'LLaMA 3.2 (OSS)':<20} {'GPT-4o-mini'}")
print("-" * 60)
print(f"{'Avg Latency':<30} {summary['oss']['avg_latency_seconds']}s{'':<15} {summary['frontier']['avg_latency_seconds']}s")
print(f"{'Cost per call':<30} {'$0.00 (local)':<20} {'~$0.000023'}")
print(f"{'Cost for 55 eval calls':<30} {'$0.00':<20} {'~$' + str(round(total_cost, 4))}")
print(f"{'Cost per 1M calls':<30} {'$0.00':<20} {'~$' + str(round(cost_per_call * 1_000_000, 2))}")
print(f"{'Hosting cost':<30} {'Local machine':<20} {'Pay per token'}")
print(f"{'Setup required':<30} {'Ollama install':<20} {'API key only'}")
print(f"{'Privacy':<30} {'100% local':<20} {'Data sent to OpenAI'}")
print(f"{'Max context':<30} {'128K tokens':<20} {'128K tokens'}")
print("=" * 60)