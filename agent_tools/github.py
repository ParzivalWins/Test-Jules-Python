import urllib.request
import json
import os

class GitHubTool:
    def __init__(self):
        self.token = os.environ.get('GITHUB_TOKEN')
        self.headers = {
            'Authorization': f'token {self.token}',
            'Accept': 'application/vnd.github.v3+json'
        }

    def _query_github(self, url, method='GET', data=None):
        req = urllib.request.Request(url, headers=self.headers, method=method)
        if data:
            req.add_header('Content-Type', 'application/json')
            req.data = json.dumps(data).encode('utf-8')

        try:
            with urllib.request.urlopen(req) as response:
                if response.status == 204:
                    return True
                result = json.loads(response.read().decode('utf-8'))
                return result
        except urllib.error.HTTPError as e:
            print(f"HTTP Error: {e.code} - {e.reason}")
            try:
                error_body = json.loads(e.read().decode('utf-8'))
                print(f"Error details: {error_body}")
            except:
                pass
            return None
        except Exception as e:
            print(f"Error querying GitHub API: {e}")
            return None

    def get_repo_info(self, owner, repo):
        url = f"https://api.github.com/repos/{owner}/{repo}"
        return self._query_github(url)

    def create_issue(self, owner, repo, title, body):
        url = f"https://api.github.com/repos/{owner}/{repo}/issues"
        data = {
            "title": title,
            "body": body
        }
        return self._query_github(url, method='POST', data=data)
