import requests

def get_github_activity(username):
    url = f"https://api.github.com/users/{username}/events/public"
    response = requests.get(url)

    if response.status_code != 200:
        print("Error:", response.json().get("message", "Unknown error"))
        return

    events = response.json()

    if not events:
        print("No recent public activity found.")
    else:
        print(f"\nRecent activity for {username}:")
        for event in events[:10]:  # show latest 10 activities
            event_type = event["type"]
            repo = event["repo"]["name"]
            created = event["created_at"]
            print(f"- [{created}] {event_type} on {repo}")
           



def get_github_repos(username):
    url = f"https://api.github.com/users/{username}/repos"
    response = requests.get(url)

    if response.status_code != 200:
        print("Error:", response.json().get("message", "Unknown error"))
        return

    repos = response.json()

    if not repos:
        print("No public repositories found.")
    else:
        print(f"\nPublic repositories of {username}:")
        for repo in repos:
            print(f"- {repo['name']} ({repo['stargazers_count']}, Forks: {repo['forks_count']})")


if __name__ == "__main__":
    username = input("Enter GitHub username: ")
    get_github_activity(username)
    get_github_repos(username)