# Beads AI Agent Prompts Investigation

## Overview

This directory contains alternative system prompts specifically designed to optimize the performance of OpenAI's Codex and Google's Gemini when working with the `beads_rust` (`br`) issue tracker and `beads_viewer` (`bv`) context tools. The default `AGENTS.md` provided by `br agents --add` is highly effective for Claude, but different AI models have distinct strengths and weaknesses that require tailored prompt engineering strategies.

## Prompt Strategies

### Codex (`agents.codex.md`)

**Problem Context:** Codex excels at local context gathering and code generation but often struggles with complex, multi-step orchestration and maintaining long-term state awareness compared to advanced reasoning models.

**Solution Strategy:**
* **Strict Checklist Architecture:** The prompt is broken down into explicitly numbered, linear steps (Find, Claim, Context, Implement, Complete). This compensates for weaker orchestration by providing a rigid framework.
* **Command Templates:** Explicit shell command blocks are provided for every single action so the model doesn't need to recall or synthesize the correct syntax from prose.
* **Constraint Highlighting:** The most critical invariants (like manual `git commit` requirements) are placed at the very bottom so they remain fresh in the context window immediately before action generation.

### Gemini (`agents.gemini.md`)

**Problem Context:** Gemini possesses a massive context window (often 1M-2M tokens) and excels at ingesting vast amounts of architectural data. However, it can sometimes suffer from "lost in the middle" phenomena or prioritize creative problem-solving over strict adherence to rigid systemic constraints (like not running git commands automatically).

**Solution Strategy:**
* **Front-Loaded Critical Constraints:** The absolute most important invariants (No Auto-Git, Manual Commit Required, WAL mode cautions) are placed at the very top of the document in a visually aggressive "CRITICAL INVARIANTS" block. This ensures they are parsed first and anchored strongly.
* **Context Utilization:** The prompt explicitly encourages Gemini to use `bv` (like `warp_grep`) to gather broad architectural context, playing to its massive context window strength.
* **Visual Anchoring:** The use of emojis and distinct Markdown sections helps structure the massive context it will inevitably build, keeping the orchestration instructions salient.

## Files

* `agents.codex.md`: The optimized system prompt for Codex-based agents.
* `agents.gemini.md`: The optimized system prompt for Gemini-based agents.
* `notes.md`: Development notes and research.

## Usage

These prompts are intended to be placed in an `AGENTS.md` or `.agent/` directory within a repository to override or supplement the default `br` blurb when a specific model CLI is detected.
