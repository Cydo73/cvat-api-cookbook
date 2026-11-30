---
title: 'Get a token and check it'
weight: 1
---

## Goal

Create a personal access token and confirm it works by asking CVAT who you are.

## Before you start

You need a CVAT Online account. Create a token in the app under Profile, then Security, and choose an expiry date. Keep the token secret. Store it in an environment variable and never type it into a command.

## cURL

Run these in Git Bash:

```bash
export CVAT_TOKEN="paste your token here"
curl -s -w "\nHTTP status: %{http_code}\n" -H "Authorization: Bearer $CVAT_TOKEN" https://app.cvat.ai/api/users/self
```

## Postman

Create a GET request to `{{base_url}}/api/users/self`. The collection uses a bearer token stored in the secret variable `token` of the `CVAT Online` environment. Send the request, and you should see `200 OK` and a body with your `username`.

The collection is in the repository: [cvat-cookbook.postman_collection.json](https://github.com/Cydo73/cvat-api-cookbook/blob/main/postman/cvat-cookbook.postman_collection.json).

## Python SDK

```python
import os
from cvat_sdk import make_client

with make_client("https://app.cvat.ai", access_token=os.environ["CVAT_TOKEN"]) as client:
    me = client.users.retrieve_current_user()
    print(me.id, me.username)
```

## What you should see

The reply shows your user details, and the last line shows the status. Output shortened to the main fields:

```json
{
  "id": 123456,
  "username": "alice",
  "is_active": true
}
HTTP status: 200
```

## Common problems

**The terminal says `export` is not recognized.** You are in PowerShell. Use Git Bash, or in PowerShell set the token with `$env:CVAT_TOKEN="paste your token here"`.

**You get `HTTP status: 401`.** The token is wrong, expired or revoked. In Git Bash, run `echo ${#CVAT_TOKEN}`. It should print a number around 40. If it prints 0, the variable is not set in this window.

**The token worked, then stopped working.** A new terminal window does not remember the variable. Set it again.
