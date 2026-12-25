# habit130

## Product

This repository owns the bilingual GitHub profile and its artwork. Read
[CONTEXT.md](CONTEXT.md) for approved public information and attribution.
Keep private information and internal procedures off the profile. Never put
credentials in repository files, issues, PRs, review feedback or handovers.
Changes to other repositories, accounts or settings need separate
authorization.

## Local verification

Use the trusted external `agov` from the registered checkout. Discussion and
research are read-only. For implementation or handover, run `agov inspect --json`
first. Check scope with `--path <file>` and resume the existing goal if present.
If registration or authorization is unclear, pause the affected work and ask habit.
Do not install, register or change policy on your own.

Start a new delivery on a clean `<type>/<kebab-slug>` branch from the latest
`origin/main`. Use `agov start --intent "<request>"` for new profile work.
Keep one writer per branch and isolate parallel work in separate checkouts.
Integrate in the registered checkout, one branch at a time.

## Profile checks

- During edits, check the affected links, translation or artwork first.
  Broaden the review for shared layout changes or uncertain impact. Before
  delivery check the diff with `git diff --check` and `git diff --cached --check`.
  Delivery runs the pinned offline profile check. Use
  `python3 -I scripts/check_profile.py` from the root for early feedback
  or to compare copies. Changes to either copy require maintainer review
  and a comparison before updating the approved policy.
- Compare both languages with current public project sources. Check identity,
  links, attribution and any limitations manually.
- Inspect both GitHub branch READMEs at desktop width and 375 px in light
  and dark mode. Follow the [artwork checks](assets/profile/README.md).
  For a new wordmark, show three rendered options and get habit's selection.
  Keep previews and machine-specific records in ignored `.local/`.

## Independent review

After committing, run `agov deliver --json` for profile work. Add `--goal <id>`
when needed. For `review_required`, give independent read-only reviewers
only the packet and repository access without the implementation conversation.
Follow the tool's review scope. Each clear verdict covers the full change.
Avoid duplicating an active request or repeating automated checks during review.
Check the request digest and submit all original JSON
responses together from outside the repository with repeated `--feedback <file>`
arguments. Resolve blocking findings and rerun. Never self-review or rewrite feedback.

Local technical acceptance requires `accepted`, `receipt.current` true and
`receipt.head` equal to the reviewed commit. Sensitive changes such as agent
instructions, workflows and verification scripts require a separate ordinary
PR for habit's review. A local receipt cannot approve them.

## GitHub delivery

Use English Conventional Commits. When authorized, push only the work branch
to `Habit130/habit130` and open an English PR against `main` with motivation,
changes, verification and any closing issue link. Keep independent PRs unstacked.
Check the exact remote head, reviews and checks. Report missing evidence.
Only habit may squash-merge. Never enable auto-merge, force-push or rewrite
remote history. After merge, verify the actual result on `origin/main`.
