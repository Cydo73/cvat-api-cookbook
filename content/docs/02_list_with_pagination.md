---
title: 'List with pagination'
weight: 2
---

## Goal

Get tasks one page at a time and read the fields that describe the pages.

## Before you start

Finish recipe 1, so that your token is set in the `CVAT_TOKEN` variable.

## cURL

Run this in Git Bash:

```bash
curl -s -w "\nHTTP status: %{http_code}\n" -H "Authorization: Bearer $CVAT_TOKEN" "https://app.cvat.ai/api/tasks?page=1&page_size=10"
```

Keep the quotes around the address. Without them, the `&` splits the command in two.
`page` is the page number, and `page_size` is how many tasks come back on each page.

## Postman

Create a GET request to `{{base_url}}/api/tasks`. In the Params tab, add `page` with the value 1 and `page_size` with the value 10. The collection uses a bearer token stored in the secret variable `token`. Send the request, and you should see `200 OK`.

![Postman run results](../../images/postman-run-results.png)

## Python SDK

```python
import os
from cvat_sdk import make_client

with make_client("https://app.cvat.ai", access_token=os.environ["CVAT_TOKEN"]) as client:
    tasks = client.tasks.list()
    print(len(tasks))
```

The SDK reads every page for you and returns all the tasks in one list.

## What you should see

The reply has four fields that describe the pages. Output shortened to the main fields:

```json
{
  "count": 1,
  "next": null,
  "previous": null,
  "results": [
    {
      "id": 2792061,
      "name": "balcony task",
      "project_id": 469111,
      "status": "annotation"
    }
  ]
}
HTTP status: 200
```

- `count` is the total number of tasks, across all pages.
- `next` is the address of the next page. It is `null` when there is no next page.
- `previous` is the address of the previous page. It is `null` on the first page.
- `results` holds the tasks on this page.

## Common problems

**The command seems to run, then another command fails.** The address was not in quotes, so the `&` split the command. Put the whole address in double quotes.

**`results` is empty.** You have no tasks in this account yet. Create one first, or check that you are using the right account.

**You get `HTTP status: 401`.** The token is wrong, expired or revoked. See recipe 1.
