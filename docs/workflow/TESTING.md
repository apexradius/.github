# GitHub organization metadata - Testing

## Local verification with E.D.I.T.H.

On a Mac with E.D.I.T.H. installed, run `edith plan` from the repository root. It reads the cached default branch. Refresh `origin/main` first. A plan lists checks without running them.

Run `edith verify` on a clean checkout of the proposed commit on the designated verifier. Use the resulting receipt only for that commit. If the verifier refuses or the commit changes, resolve the cause and run it again.

Keep all required project checks, reviews and release approvals. Missing results are a hold. Local success alone never authorizes a merge or deployment.

## Purpose

| Question | Answer |
| --- | --- |
| Whom? | Reviewers. |
| What? | Source quality and rendered acceptance. |
| Where? | This owning project, `docs/workflow/TESTING.md`, and the linked canonical sources below. |
| Why it exists? | Apply source quality and rendered acceptance to present Apex Radius clearly and give contributors appropriate community defaults. |
| Why this approach? | Use standard GitHub Markdown surfaces and current company facts while keeping policy in ApexOS. |
| Why it matters? | An agent can update public identity without inventing software architecture or unsupported commitments. |

For a content change, check factual provenance, Markdown links, whitespace and an appropriately scoped redacted secret scan. After authorized publication, inspect the actual organization profile or affected default document. Local source checks cannot prove GitHub displayed the intended revision. No live profile/mailbox check ran in this reconstruction.

## Local checks

Run from the repository root with Python 3.10 or newer, as required by the
pinned CommonMark parser. The navigation checks use it to distinguish rendered
links and headings from code examples. There is no application build or
configured general-purpose formatter/linter.

Create and activate a repository-local virtual environment, then install the
pinned validation dependencies before running the checker or its fixtures.
CI installs the same pins.

```bash
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r tools/requirements-workflow.txt
```

Static documentation and hygiene checks:

```bash
git diff --check
python3 tools/check_workflow.py --tracked
gitleaks detect --source . --no-banner --redact
```

Gitleaks must already be available on PATH; report an unavailable scan rather
than claiming it passed. Its redacted output must not be replaced with secret values.
For committed changes, give `git diff --check` the reviewed base and candidate revisions.

`check_workflow.py [root] [--tracked] [--budget WORDS]` checks the required
workflow files, local navigation and a default 3,500-word core reading budget.
The root `README.md` is required and must link to `prompt.md`. Its words do not
count toward the core reading budget. Local links are checked for path case,
repository containment and Markdown heading fragments.
`--tracked` also checks that checked documents and linked files are tracked or staged. It does not fetch
external links, inspect live GitHub rendering, or establish agent comprehension.

Keep `review.json` as dated evidence. Record current review results and
stage outcomes in the pull request. Each requires its own evidence.

The Test phase separately runs the behavioral checker fixtures:

```bash
python3 -m unittest discover -s tools -p 'test_*check.py'
```

The local gate runs the workflow checker and these fixtures at the exact pull
request head before merge.
Verify delivery separately after approved publication.

## Continue

Return to [INDEX.md](../../INDEX.md) and finish all routes relevant to the latest task before acting. After verification, update affected owning facts, REPORT and HANDOFFS.
