#!/usr/bin/env python3
"""Quick test to verify analysis results are loading"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent / "engine-metrics-agent" / "src" / "ai"))

from data_loader import load_latest_stockfish_analysis, build_agent_context, context_to_prompt_text

print("Testing Stockfish analysis loading...")
print("-" * 60)

# Test 1: Load analysis directly
analysis = load_latest_stockfish_analysis()
if analysis:
    print("✓ Analysis loaded successfully!")
    print(f"  File: {analysis.get('_analysis_file')}")
    print(f"  Games analyzed: {analysis.get('total_games_analyzed')}")
    print(f"  Analysis depth: {analysis.get('analysis_depth')}")
    patterns = analysis.get('error_patterns', {})
    print(f"  Total errors: {patterns.get('total_errors', 0)}")
    print(f"  Blunders/game: {patterns.get('blunders_per_game', 0):.2f}")
else:
    print("✗ No analysis results found")
    print("  Make sure you've run: python scripts/analyze_ytd_games.py")

print("\n" + "-" * 60)
print("Testing full context build...")
print("-" * 60)

# Test 2: Build full context
ctx = build_agent_context(include_pgn_games=False, include_docs=False, verbose=True)
if ctx.get('stockfish_analysis'):
    print("✓ Stockfish analysis included in context!")
else:
    print("✗ Stockfish analysis NOT in context")

print("\n" + "-" * 60)
print("Sample context output (first 2000 chars):")
print("-" * 60)
prompt_text = context_to_prompt_text(ctx)
print(prompt_text[:2000])
print("\n[... output truncated ...]")
