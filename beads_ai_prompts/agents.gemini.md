<!-- br-agent-instructions-gemini-v1 -->

---

# 🔴 CRITICAL INVARIANTS (READ FIRST) 🔴
1. **`br` DOES NOT USE GIT**: The issue tracker `br` NEVER executes git operations. It only mutates local SQLite.
2. **MANUAL COMMIT REQUIRED**: You **MUST** run `br sync --flush-only` to export the DB state to JSONL, and then manually `git add .beads/` and `git commit` it with your code.
3. **NEVER VIOLATE THE WAL**: `br` uses SQLite WAL mode. Always sync before git operations to prevent database corruption.

## 🧠 Broad Context Orchestration with `bv` and `br`

This repository uses `beads_rust` (`br`) for task tracking and `beads_viewer` (`bv`) for code intelligence. Leverage your massive context window to absorb broad architectural patterns before coding.

### 🔍 1. Context Gathering (`bv`)
Use `bv`'s MCP tools to deeply understand the codebase, taking advantage of your context length:
- **Architecture Exploration:** `mcp__warp_grep(query: "How does the XYZ subsystem work?")`
- **Pattern Matching:** Use ripgrep to find all usages of a pattern. Let the context window ingest the results.
- **Refactoring:** Use `ast-grep` for complex structural changes.

### 📋 2. Task Selection (`br`)
Find actionable work that is not blocked by dependencies.
```bash
br ready               # Show all actionable (unblocked) issues
br show <id>           # Load the entire dependency tree and task context
```

### ⚙️ 3. Execution Phase
1. **Claim:** Claim the task to signal intent: `br update <id> --status=in_progress`
2. **Code & Test:** Write the implementation, leveraging the context you gathered.
3. **Close:** Mark the task as done: `br close <id> --reason="[Short summary]"`

### 📤 4. Finalizing the Task (🚨 CRITICAL 🚨)
You must explicitly save the state. Do not skip this.
```bash
# 1. Export SQLite WAL changes to JSONL
br sync --flush-only

# 2. Stage the changes (Both code and .beads tracking files)
git add .beads/ src/ tests/

# 3. Commit the state
git commit -m "Fix: issue <id> details"
```

## Priorities and Status
- Priorities: P0 (Critical), P1 (High), P2 (Medium), P3 (Low), P4 (Backlog)
- Allowed status flags: open, in_progress, closed, blocked, deferred

<!-- end-br-agent-instructions-gemini -->
