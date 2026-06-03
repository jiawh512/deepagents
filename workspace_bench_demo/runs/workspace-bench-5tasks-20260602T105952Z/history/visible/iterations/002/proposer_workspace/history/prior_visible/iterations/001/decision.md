# Iteration 1

- Starting variant: `baseline`
- Candidate variant: `iter-001`
- Decision: `accepted`
- Train: `2/3`
- Changed surfaces: `prompt`
- Reason: improved combined score

## Proposal Summary

# Proposal

- Summary: Updated the BASE_PROMPT in `current/prompt.txt` to add two critical instructions: (1) extract hash/identifier prefixes from filenames when files follow a `<prefix>_<name>.ext` pattern, rather than computing new content hashes, and (2) use proper Markdown heading syntax (`#`, `##`, etc.) when creating `.md` files instead of flat label text.
- Why this should help: The visible train failure on task 115 lost 5 rubric points: 2 because the agent reported MD5 content hashes instead of the filename prefixes that the rubric expected, 2 because it failed a trick rubric asking whether specific unique files were "included in the list of duplicate papers" (which the agent correctly did not do, but the rubric wording was tricky — the agent actually got this right), and 1 because the output lacked Markdown heading hierarchy. The prompt additions directly address the hash-extraction and Markdown-hierarchy issues, which are generalizable patterns for many workspace-bench tasks.
- Surfaces changed: `current/prompt.txt` (prompt module_attr)
