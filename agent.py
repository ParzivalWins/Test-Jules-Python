import sys
from agent_tools.linear import LinearTool
from agent_tools.github import GitHubTool

def check_linear_repos():
    print("Checking Linear backlog for repository identification...")
    linear = LinearTool()

    backlog_issues = linear.get_backlog_issues()

    if not backlog_issues:
        print("Failed to query Linear or no backlog issues found.")
        return

    missing_repos = []
    for issue in backlog_issues:
        text_to_search = (issue.get('description') or '') + " " + issue.get('title', '')
        has_repo = 'github.com' in text_to_search or 'repo' in text_to_search.lower() or 'repository' in text_to_search.lower()
        if not has_repo:
            missing_repos.append(issue)

    print(f"Total Backlog issues: {len(backlog_issues)}")
    print(f"Issues missing repo identification: {len(missing_repos)}")

    if missing_repos:
        print("\nThe following issues are missing repository identification:")
        for issue in missing_repos[:5]: # Show first 5
            print(f"- {issue['title']} ({issue['id']})")
        if len(missing_repos) > 5:
            print(f"... and {len(missing_repos) - 5} more.")

        print("\nCreating a tracker issue in Linear for this cleanup task...")

        # Avoid creating duplicate issues if one already exists
        tracker_exists = any("Update Backlog Items with Repository Information" in issue.get('title', '') for issue in backlog_issues)
        if tracker_exists:
             print("Tracker issue already exists.")
             return

        new_issue = linear.create_issue(
            title="Update Backlog Items with Repository Information",
            description="Several backlog items are missing repository identification. This needs to be updated per agents.md rules."
        )
        if new_issue:
            print(f"Successfully created tracker issue: {new_issue['title']} ({new_issue.get('url', 'URL not available')})")
        else:
            print("Failed to create tracker issue.")

if __name__ == "__main__":
    check_linear_repos()
