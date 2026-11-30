\---

title: 'Get a token and check it'

weight: 1

\---



\## Goal



Create a personal access token and confirm it works by asking CVAT who you are.



\## Before you start



You need a CVAT Online account. Create a token in the app under Profile, then Security, and choose an expiry date. Keep the token secret. Store it in an environment variable and never type it into a command.



\## cURL



Run these in Git Bash:



```bash

export CVAT\_TOKEN="paste your token here"

curl -s -w "\\nHTTP status: %{http\_code}\\n" -H "Authorization: Bearer $CVAT\_TOKEN" https://app.cvat.ai/api/users/self

```



\## Postman



To be added.



\## Python SDK



```python

import os

from cvat\_sdk import make\_client



with make\_client("https://app.cvat.ai", access\_token=os.environ\["CVAT\_TOKEN"]) as client:

&#x20;   me = client.users.retrieve\_current\_user()

&#x20;   print(me.id, me.username)

```



\## What you should see



The reply shows your user details, and the last line shows the status. Output shortened to the main fields:



```json

{

&#x20; "id": 123456,

&#x20; "username": "alice",

&#x20; "is\_active": true

}

HTTP status: 200

```



\## Common problems



\*\*The terminal says `export` is not recognized.\*\* You are in PowerShell. Use Git Bash, or in PowerShell set the token with `$env:CVAT\_TOKEN="paste your token here"`.



\*\*You get `HTTP status: 401`.\*\* The token is wrong, expired or revoked. In Git Bash, run `echo ${#CVAT\_TOKEN}`. It should print a number around 40. If it prints 0, the variable is not set in this window.



\*\*The token worked, then stopped working.\*\* A new terminal window does not remember the variable. Set it again.

