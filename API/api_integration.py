import json
from pathlib import Path
from urllib.request import Request, urlopen

API_DIR = Path(__file__).parent

def fetch_json(url):
    request = Request(
        url,
        headers={"User-Agent": "DeveloperPortfolio-Student-Project"}
    )
    with urlopen(request, timeout=20) as response:
        print(f"HTTP Status: {response.status} - {response.reason}")
        return json.loads(response.read().decode("utf-8"))

def save_json(filename, data):
    path = API_DIR / filename
    with path.open("w", encoding="utf-8") as file:
        json.dump(data, file, indent=4)
    print(f"Saved: {path.name}")

def main():
    print("===== GITHUB REST API =====")
    profile = fetch_json("https://api.github.com/users/tanishqs55")
    save_json("github_profile.json", profile)

    print(f"Name: {profile.get('name')}")
    print(f"Public repositories: {profile.get('public_repos')}")
    print(f"Followers: {profile.get('followers')}")
    print(f"Account created: {profile.get('created_at')}")

    print("\n===== JSONPLACEHOLDER REST API =====")
    posts = fetch_json("https://jsonplaceholder.typicode.com/posts")
    save_json("sample_posts.json", posts)

    print(f"Total posts retrieved: {len(posts)}")
    if posts:
        print(f"First post title: {posts[0].get('title')}")

if __name__ == "__main__":
    try:
        main()
    except Exception as error:
        print(f"API request failed: {error}")
