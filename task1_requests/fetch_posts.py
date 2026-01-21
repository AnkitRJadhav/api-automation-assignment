import requests
import json

URL = "https://jsonplaceholder.typicode.com/posts"
OUTPUT_FILE = "first_five_posts.json"


def fetch_posts():
    response = requests.get(URL, timeout=10)

    if response.status_code != 200:
        raise Exception(f"Failed to fetch posts. Status: {response.status_code}")

    posts = response.json()

    required_keys = {"userId", "id", "title", "body"}

    for post in posts:
        if not required_keys.issubset(post.keys()):
            raise Exception("Post schema validation failed")

    with open(OUTPUT_FILE, "w", encoding="utf-8") as file:
        json.dump(posts[:5], file, indent=4)

    print("First 5 posts saved successfully.")


if __name__ == "__main__":
    fetch_posts()
