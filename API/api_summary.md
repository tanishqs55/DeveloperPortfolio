# API Integration and Documentation

## 1. What is a REST API?

A REST API (Representational State Transfer Application Programming Interface)
allows different software applications to communicate over HTTP.

It uses methods such as GET, POST, PUT, and DELETE to access and manage
resources through URLs.

## 2. HTTP Status Codes

| Status Code | Meaning | Explanation |
|---|---|---|
| 200 | OK | The request was successful and the server returned the requested data. |
| 404 | Not Found | The requested resource or URL could not be found on the server. |

## 3. GitHub REST API

The GitHub API was used to retrieve public profile information.

**API Endpoint:**
https://api.github.com/users/tanishqs55

**Saved Response:** `github_profile.json`

The following command extracts selected fields:

```bash
jq '{name: .name, repos: .public_repos, followers: .followers, joined: .created_at}' API/github_profile.json
```

## 4. JSONPlaceholder REST API

JSONPlaceholder was used to retrieve sample post data.

**API Endpoint:**

https://jsonplaceholder.typicode.com/posts

**Saved Response:** `sample_posts.json`

The API returned HTTP 200 OK and provided 100 sample posts.

The following command counts the total number of posts:

```bash
jq 'length' API/sample_posts.json
```

## 5. Python API Integration Script

**Script:** `api_integration.py`

The Python script uses HTTP requests to retrieve data from two public APIs:

- GitHub REST API: retrieves public GitHub profile information.
- JSONPlaceholder API: retrieves sample post data.

The script displays HTTP status codes, selected profile information, the total number of posts, and saves the API responses as JSON files.

Both API requests were tested successfully and returned HTTP 200 OK.

## 6. Understanding jq

`jq` is a command-line tool used to read, filter, and process JSON data.

Example:

```bash
jq '{name: .name, repos: .public_repos, followers: .followers, joined: .created_at}' API/github_profile.json
```

This command extracts the GitHub profile name, public repository count, followers, and account creation date.

## 7. HTTP 200 and 404 Testing

- **HTTP 200 OK:** The server successfully processed the request and returned the requested data.
- **HTTP 404 Not Found:** The requested resource does not exist or cannot be found.

These status codes help identify whether an API request succeeded or failed.
