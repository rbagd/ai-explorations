# AI Explorations

I researched the issue regarding the `beans prime` template and updated `prompt.tmpl` with the requested improvements.

## Summary of Changes to `prompt.tmpl`

1. **Rules Section Added:** A new `## Rules` section forces the agent to obey the following instructions:
   - Do not start working on a bean when asked to create it.
   - Only work on ONE bean at a time.
   - Escape backticks in CLI commands properly.
   - Always use `- [ ]` format for checklists in the body.
   - Treat Epics with descriptions as append-only.
2. **Context Optimization (jq):** A new `## Finding Work & Context Optimization` section was added with examples of using `jq` to extract just the ID and Title of ready beans, or specific fields when showing a bean.
3. **Trimmed Modifying Body Content:** Replaced verbose examples with a short description of the update flags in `## CLI Commands`.
4. **Trimmed Relationships & Concurrency:** Both sections were condensed into a single `## Relationships & Concurrency` block that fits onto three bullet points.
5. **Trimmed GraphQL Queries:** The GraphQL section was significantly shortened to only include a single, effective example and explicitly states to "Optimize by fetching exactly what you need."

## Repository modifications

A patch `beans-template.diff` was generated containing these changes. You can review and apply this diff manually to your existing checkout.