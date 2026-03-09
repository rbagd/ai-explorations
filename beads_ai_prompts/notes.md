# Notes for AI Agent Prompts

## Research on Codex and Gemini characteristics

* **Codex**:
    - Good at context gathering and code generation.
    - Weaker at multi-step orchestration (it is essentially predicting the next thing rather than reasoning extensively like Claude or advanced GPT models).
    - *Strategy*: Use rigid, checklist-based orchestration. Break workflows into linear steps. Explicitly demand it runs `br ready` first, then claims the issue. Use clear command examples. Provide highly structured formatting.

* **Gemini**:
    - Known for massive context windows (up to 1M-2M tokens).
    - Can struggle with "lost in the middle" or following strict constraints if they are buried in text.
    - *Strategy*: Exploit its context window by encouraging broad searches with `bv` (warp_grep) before making changes. Use very prominent, visually distinct markers (like `CRITICAL` or `WARNING`) for invariants, especially the fact that `br` NEVER executes git commands and changes must be manually committed. Keep the prompt compact so instructions remain highly salient.
