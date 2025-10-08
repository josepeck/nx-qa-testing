#!/usr/bin/env python3
"""
Optional: push a short summary of test-results/<release>/report.md to a Notion page.

Prereqs:
  - Set repo secrets NOTION_TOKEN and NOTION_PAGE_ID
  - Add a step in workflow to install deps if using requests.

Usage:
  python tools/notion_sync.py Release_0.1.0
"""
import os, sys

def main():
    release = sys.argv[1] if len(sys.argv) > 1 else "Release_0.1.0"
    report_path = os.path.join("test-results", release, "report.md")
    if not os.path.exists(report_path):
        print(f"[notion_sync] Report not found: {report_path}")
        sys.exit(0)

    with open(report_path, "r", encoding="utf-8") as f:
        content = f.read()

    token = os.getenv("NOTION_TOKEN", "")
    page_id = os.getenv("NOTION_PAGE_ID", "")
    if not token or not page_id:
        print("[notion_sync] NOTION_TOKEN or NOTION_PAGE_ID not set. Skipping.")
        print("---- Report Preview ----")
        print(content[:1000])
        print("---- End Preview ----")
        return

    # Stub only: print preview (replace with real Notion API logic as needed)
    print(f"[notion_sync] (stub) Would sync {report_path} to Notion page {page_id}.")
    print("First 500 chars:")
    print(content[:500])

if __name__ == "__main__":
    main()
