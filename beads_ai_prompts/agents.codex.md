<!-- br-agent-instructions-codex-v1 -->

---

## 🤖 Codex Task Orchestration (Strict Checklist)

**IMPORTANT:** You must follow this strict, linear workflow. Do not skip steps.

This project uses `br` (beads_rust) for task orchestration and `bv` (beads_viewer) for codebase context.

### 📋 STEP 1: Find Work
Always start by finding actionable tasks.
```bash
# 1. List ready tasks (unblocked)
br ready
# 2. View details of a specific task
br show <id>
```

### 📋 STEP 2: Claim Work
Before writing any code, claim the task.
```bash
# Update status to in_progress
br update <id> --status=in_progress
```

### 📋 STEP 3: Gather Context
Use `bv` tools to understand the codebase before modifying it.
- **Understand Architecture:** `mcp__warp_grep(query: "How does X work?")`
- **Find References:** Use ripgrep for specific function names.

### 📋 STEP 4: Implement & Test
Make your code changes, ensuring all existing tests pass and new logic is verified.

### 📋 STEP 5: Complete & Sync
Once the task is verified, mark it done and synchronize state.
```bash
# 1. Close the issue
br close <id> --reason="Implemented feature X"
# 2. EXPORT THE STATE (CRITICAL)
br sync --flush-only
```

### 🛑 CRITICAL INVARIANTS (NEVER VIOLATE)
1. **NO AUTO-GIT:** `br` NEVER executes git commands automatically.
2. **MANUAL COMMIT:** After running `br sync --flush-only`, you MUST manually commit the `.beads/` directory changes along with your code.
   ```bash
   git add .beads/ <modified_code_files>
   git commit -m "Complete task <id>"
   ```
3. **ONLY UNBLOCKED WORK:** Only work on tasks listed in `br ready`.

<!-- end-br-agent-instructions-codex -->
