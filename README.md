# NX QA Testing Repo

A lightweight, GitHub-first way to manage **manual test cases**, **release test runs**, and **evidence**—while linking to Jira and sharing reports in Notion.

## Why this repo?
- Keep test cases and results **version-controlled** and reviewable in PRs.
- Reduce tool sprawl (Jira ⇄ GitHub, optional Notion preview).
- Designed to grow into automation (SITL/bench) later without rework.

## Structure
```
.
├─ test-cases/                 # Human-readable test specs (Markdown)
│  ├─ nx-platform/
│  │  └─ login/README.md       # Example UI flow with screenshots
│  └─ nx-robotics/
│     └─ precision-landing/README.md
├─ test-results/               # Per-release/cycle execution evidence
│  └─ Release_0.1.0/
│     ├─ report.md             # Checklist + pass/fail + links to bugs
│     └─ artifacts/            # Screenshots, logs, HARs
├─ tools/
│  ├─ notion_sync.py           # (Optional) push summary to Notion
│  └─ release_report.sh        # (Optional) helper to aggregate results
└─ .github/
   ├─ ISSUE_TEMPLATE/
   │  ├─ test_case_template.yml
   │  └─ test_run_template.yml
   └─ workflows/qa-report.yml  # Archive results; optional Notion sync
```

## Conventions
- **Test cases** live under `test-cases/<domain>/<feature>/README.md`
  - Use sections: *Preconditions*, *Steps*, *Expected*, *Evidence*.
  - Link related Jira IDs, e.g., `NX-1234`.
- **Screenshots/video** go under a local `assets/` folder and are referenced with **relative paths** in Markdown:
  ```md
  ![Login success banner](./assets/step-2-login-success.png "Visible ≤5s")
  ```
- **Test runs** per release go in `test-results/<release>/report.md` with a checklist and links to artifacts and Jira bugs.

## Quickstart
```bash
# 1) Initialize repo locally
git init
git lfs install
git lfs track "*.png" "*.jpg" "*.gif" "*.mp4"

# 2) Add & commit
git add .gitattributes .gitignore README.md test-cases test-results tools .github
git commit -m "feat(qarepo): bootstrap QA testing repo"

# 3) Create a GitHub repo & push (requires GitHub CLI)
gh repo create nx-qa-testing --public --source=. --remote=origin --push
# or manually: create repo on GitHub, then:
# git remote add origin git@github.com:<you>/nx-qa-testing.git && git push -u origin main
```

## Jira integration (highly recommended)
- Install **GitHub for Jira** in your Jira Cloud instance.
- Include Jira keys (e.g., `NX-123`) in PR titles/commits to auto-link.

## Notion reporting (simple mode)
- Paste the link to `test-results/<release>/report.md` into Notion and choose **“Paste as preview”** for a live view.

## Notion reporting (advanced, optional)
- Set secrets in GitHub → Repo Settings → *Secrets and variables* → *Actions*:
  - `NOTION_TOKEN` and `NOTION_PAGE_ID`
- Run the `QA Report` workflow (manual) to push a summary via `tools/notion_sync.py`.

## Roadmap
- Add SITL/bench runners that dump screenshots/logs into `test-results/<release>/artifacts/`.
- Generate HTML dashboards from Markdown in CI.
- Optional: Replace Zephyr entirely by keeping ground truth here.
