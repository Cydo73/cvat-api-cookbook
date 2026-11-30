---
title: 'Filter lists'
weight: 3
---

## Goal

Get only the tasks that match a condition, using a filter.

## Before you start

Finish recipe 1, so that your token is set in the `CVAT_TOKEN` variable.
The filter is a JSON Logic expression. This example matches tasks whose status is `annotation`.

## cURL

Run this in Git Bash:

```bash
curl -s -G "https://app.cvat.ai/api/tasks" \
  --data-urlencode 'filter={"==": [{"var": "status"}, "annotation"]}' \
  -H "Authorization: Bearer $CVAT_TOKEN" \
  -w "\nHTTP status: %{http_code}\n"
```

`-G` sends the value in the address, and `--data-urlencode` encodes the braces and quotes for you.

## Postman

Create a GET request to `{{base_url}}/api/tasks`. In the Params tab, add the key `filter` with this value, and Postman encodes it for you:

```
{"==": [{"var": "status"}, "annotation"]}
```

The collection uses a bearer token stored in the secret variable `token`. Send the request, and you should see `200 OK` and a number in `count`.

## Python SDK

```python
import os
from cvat_sdk import make_client
from cvat_sdk.core.filters import F

with make_client("https://app.cvat.ai", access_token=os.environ["CVAT_TOKEN"]) as client:
    tasks = client.tasks.list(filter=F.status == "annotation")
    for task in tasks:
        print(task.id, task.name, task.status)
```

`F.status == "annotation"` is turned into the same JSON Logic filter that the cURL command sends.

## What you should see

From cURL, output shortened to the main fields:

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

From the Python script, one line for each matching task:

```
2792061 balcony task annotation
```

## Common problems

**A plain key and value, such as `{"project_id": 469111}`, returns an error.** It is not a JSON Logic expression. The server answers `400 Bad Request` with a message like this:

```
filter: operation 'project_id' with arguments '469111' is not supported
```

Use `{"==": [{"var": "project_id"}, 469111]}` instead, or the simple parameter `?project_id=469111`.

**The result is empty.** No task matches. Change the value, for example to `completed`, and compare.

**You see a warning about the server and SDK versions.** The SDK is newer than the server. The recipe still works.
