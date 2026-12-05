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
