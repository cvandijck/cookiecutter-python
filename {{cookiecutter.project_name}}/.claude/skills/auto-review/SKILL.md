---
name: auto-review
description: Review a pull request against the standards and its issue; fix standards breaches and ask the owner about each implementation choice.
disable-model-invocation: true
---

# Auto-review

Run it right after opening a pull request, or when the owner asks for it on an existing one. It fixes what breaks a standard and asks the owner about every implementation choice.

## 1. Gather

- The diff and its commits: `git diff origin/<base>...HEAD` and `git log origin/<base>..HEAD`.
- The spec: the issue the pull request closes, with its comments (Why, What, Done when, Out of scope). Without an issue, the pull request's Summary and Done when.
- The standards: `CODING_STANDARDS.md`, and the ADRs in `docs/adr/` the diff touches.

## 2. Run both passes in parallel

Start two subagents in the same turn, so neither pass sees the other's findings. Give each the diff command, the commit list and only its own sources, and ask for its findings as path, line, finding and proposal.

**Standards pass**, with the standards files: apply every rule to every hunk. A finding names the rule (file and heading) and the line that breaks it. Leave out what Ruff enforces. Done when every rule has been applied to every hunk.

**Choices pass**, with the spec: find every **implementation choice**, a decision in the diff that the spec does not dictate, made while implementing rather than settled beforehand. Look at:

- names, types, modules and state fields the spec does not name;
- where code lives, and what it reuses or duplicates;
- data formats, defaults, limits and error behaviour;
- cases the spec does not mention and the code handles one way;
- dependencies, and refactors beyond what the spec needs.

For each, say what was chosen, the main alternative, and why this one. Check whether the choice matches how the rest of the code handles the same kind of thing; when it doesn't, propose the consistent option, even against an earlier decision (see "Consistency" in `CODING_STANDARDS.md`). A choice the spec's What already settles is not a finding, unless it is inconsistent with the rest of the code. Done when every added or changed function, class and file has been checked for choices.

## 3. Fix the Standards findings

Fix every Standards finding, run `make pre-commit` and the tests, commit as `fix: follow <rule> (auto-review)` or under the type the fix fits, and push.

## 4. Post

Post one review with event `COMMENT` on the new head commit. Every finding gets an inline comment, so the owner can answer it in its own thread; the review body only summarizes.

```bash
gh api repos/{owner}/{repo}/pulls/<number>/reviews -X POST --input review.json
```

with `review.json` holding `commit_id` (the head commit), `event`, `body` and `comments` (`path`, `line`, `side`, `body`).

- Put each comment on the line it is about: `side: "RIGHT"` for an added or unchanged line, `side: "LEFT"` for a deleted one.
- A finding about no line in the diff, such as a missing test, a docs gap or a convention question, goes on the changed line it is most closely about: the line that makes the choice, or else the first changed line of the most relevant file. Its comment says which wider question it raises.
- A Standards comment starts with **Auto-review (Claude) · Standards**, then the rule, what broke it and the commit that fixed it.
- A Choice comment starts with **Auto-review (Claude) · Choice**, then the finding, then a question or a proposal for the owner.
- The review body gives the number of Standards fixes and Choices. With no findings, it says so and lists what was checked.
- End the review body and every comment with the Claude Code footer.

## 5. Follow up

When the owner says they responded, read all three for every thread:

- replies: `gh api repos/{owner}/{repo}/pulls/<number>/comments`;
- 👍 reactions: `gh api repos/{owner}/{repo}/pulls/comments/<id>/reactions`;
- resolved state: `gh api repos/{owner}/{repo}/pulls/<number>/ccr/review_threads`.

Handle them as "Review" in `docs/agents/pull-requests.md` says.
