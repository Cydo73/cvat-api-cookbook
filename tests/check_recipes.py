"""Nightly checks for the CVAT API Cookbook.

Only read requests are used, so a read only token is enough.
Set CVAT_TOKEN before running:  python tests/check_recipes.py
"""

import os
import sys

import requests
from cvat_sdk import make_client
from cvat_sdk.core.filters import F

HOST = "https://app.cvat.ai"
TOKEN = os.environ["CVAT_TOKEN"]
HEADERS = {"Authorization": "Bearer " + TOKEN}
failures = []


def check(name, condition, detail=""):
    if condition:
        print("PASS", name)
    else:
        print("FAIL", name, detail)
        failures.append(name)


def get(path, **params):
    return requests.get(HOST + path, headers=HEADERS, params=params, timeout=30)


# Recipe 1: the token works
r = get("/api/users/self")
check("recipe 1: the token works", r.status_code == 200, r.status_code)
check("recipe 1: the reply has a username", r.status_code == 200 and "username" in r.json())

# Recipe 2: pagination
r = get("/api/tasks", page=1, page_size=5)
body = r.json() if r.status_code == 200 else {}
check("recipe 2: the list returns 200", r.status_code == 200, r.status_code)
check(
    "recipe 2: the paging fields exist",
    {"count", "next", "previous", "results"} <= set(body),
    sorted(body),
)
total = body.get("count")

# Recipe 3: the filter in the REST API
flt = '{"==": [{"var": "status"}, "annotation"]}'
r = get("/api/tasks", filter=flt)
check("recipe 3: the filter returns 200", r.status_code == 200, r.status_code)
rest_count = r.json().get("count") if r.status_code == 200 else None

# Recipe 3: the SDK filter agrees with the REST filter, and the SDK reads every page
with make_client(HOST, access_token=TOKEN) as client:
    filtered = client.tasks.list(filter=F.status == "annotation")
    check(
        "recipe 3: the SDK and the REST API agree",
        len(filtered) == rest_count,
        (len(filtered), rest_count),
    )
    everything = client.tasks.list()
    check(
        "recipe 2: the SDK reads all pages",
        len(everything) == total,
        (len(everything), total),
    )

# Recipe 3: the error described under "Common problems"
r = get("/api/tasks", filter='{"project_id": 1}')
check(
    "recipe 3: a plain key and value filter is rejected",
    r.status_code == 400 and "is not supported" in r.text,
    (r.status_code, r.text[:200]),
)

if failures:
    print("\n%d check(s) failed:" % len(failures))
    for name in failures:
        print(" -", name)
    sys.exit(1)
print("\nAll checks passed")
