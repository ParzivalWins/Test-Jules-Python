import urllib.request
import json
import os

class LinearTool:
    def __init__(self):
        self.api_key = os.environ.get('LINEAR_API_KEY')
        self.headers = {
            'Authorization': f'{self.api_key}',
            'Content-Type': 'application/json'
        }

    def _query_linear(self, query_string, variables=None):
        payload = {'query': query_string}
        if variables:
            payload['variables'] = variables

        req = urllib.request.Request(
            'https://api.linear.app/graphql',
            data=json.dumps(payload).encode('utf-8'),
            headers=self.headers
        )

        try:
            with urllib.request.urlopen(req) as response:
                result = json.loads(response.read().decode('utf-8'))
                return result
        except Exception as e:
            print(f"Error querying Linear API: {e}")
            return None

    def get_backlog_issues(self):
        query = """
        query {
          issues {
            nodes {
              id
              title
              description
              url
              state {
                name
              }
            }
          }
        }
        """
        data = self._query_linear(query)
        if data and 'data' in data and 'issues' in data['data']:
            all_issues = data['data']['issues']['nodes']
            return [issue for issue in all_issues if issue.get('state', {}).get('name') == 'Backlog']
        return []

    def get_team_id(self):
        query = """
        query {
          teams {
            nodes {
              id
              name
            }
          }
        }
        """
        data = self._query_linear(query)
        if data and 'data' in data and 'teams' in data['data'] and data['data']['teams']['nodes']:
            return data['data']['teams']['nodes'][0]['id']
        return None

    def create_issue(self, title, description):
        team_id = self.get_team_id()
        if not team_id:
            print("Could not find a team to create the issue in.")
            return None

        query = """
        mutation IssueCreate($title: String!, $description: String, $teamId: String!) {
          issueCreate(input: { title: $title, description: $description, teamId: $teamId }) {
            success
            issue {
              id
              title
              url
            }
          }
        }
        """
        variables = {
            "title": title,
            "description": description,
            "teamId": team_id
        }
        data = self._query_linear(query, variables)
        if data and 'data' in data and 'issueCreate' in data['data']:
            if data['data']['issueCreate']['success']:
                return data['data']['issueCreate']['issue']
        return None
