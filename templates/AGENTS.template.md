# Dual-Agent Workspace Instructions (Codex & Antigravity)

This repository is worked on interchangeably by **OpenAI Codex** and **Google Antigravity**.
Because the user switches agents whenever one hits a usage limit, **never leave project state trapped only in chat history**.

## Handoff Rule

1. **On Session Start / Handoff:**
   - Read `STATUS.md` in this project root.
   - Confirm the active Git branch and worktree path (`git rev-parse --show-toplevel`, `git status --short --branch`), and review both staged (`git diff --cached`) and unstaged (`git diff`) changes before making edits.
   - If the project uses `local_harness`, call `list_runs` and `inspect_run` to inspect the active run and latest checkpoint before claiming a lease.
   - Standard continuation prompt:
     > `Pick up from STATUS.md. Confirm the branch and worktree, review staged and unstaged changes, and continue from the exact next step. Update STATUS.md after the next verified milestone.`

2. **After Every Verified Milestone (Not Just Session End):**
   - Update `STATUS.md` immediately after completing and verifying a milestone so an unexpected usage-limit cutoff never loses context.
   - Always keep these five fields current in `STATUS.md`:
     1. **Goal** (and Minimum Viable Finish checklist)
     2. **Branch or Worktree** (branch name, worktree path, `HEAD` SHA, staged/unstaged status)
     3. **Last Passing Check** (exact command run and verified output)
     4. **Blocker** (current error/external dependency, or `None`)
     5. **Exact Next Step** (the exact file, function, or command the next agent should run first)

3. **Scope Discipline:**
   - Stay focused on the **Goal / Minimum Viable Finish** criteria in `STATUS.md`.
   - Record tangential ideas under `## Future / Post-MVP Parking Lot` in `STATUS.md`.
