---
title: 'Create a task from images'
weight: 4
---

## Goal

Create a task with a label and upload two images to it, using the Python SDK.

## Before you start

Finish recipe 1, so that your token is set in the `CVAT_TOKEN` variable. The token needs read and write access.
Put two small images in `recipes/sample_images`. Keep each file under about 500 KB. Large phone photos can make the upload fail.

## cURL

SDK only for now. Creating a task with cURL takes two requests, one to create the task and one to upload the images, and this recipe covers the SDK version that was tested.

## Postman

Not covered. See the Python SDK version.

## Python SDK

```python
import os
from pathlib import Path
from cvat_sdk import make_client

folder = Path("recipes/sample_images")
images = sorted(
    p for p in folder.iterdir() if p.suffix.lower() in {".jpg", ".jpeg", ".png"}
)
if not images:
    raise SystemExit("No images found in recipes/sample_images")
for p in images:
    print(p.name, round(p.stat().st_size / 1024), "KB")

with make_client("https://app.cvat.ai", access_token=os.environ["CVAT_TOKEN"]) as client:
    spec = {"name": "cookbook demo", "labels": [{"name": "building"}]}
    task = client.tasks.create(spec=spec)
    print("Created task", task.id)
    try:
        task.upload_data(resources=images)
    except Exception:
        task.remove()
        print("Upload failed, removed the empty task", task.id)
        raise
    task.fetch()
    print("Uploaded", task.size, "images to task", task.id)
```

The script creates the task first and uploads the images second. If the upload fails, it removes the empty task so that nothing is left behind.

## What you should see

```
img1.jpeg 104 KB
img2.jpeg 61 KB
Created task 2799351
Uploaded 2 images to task 2799351
```

Open the Tasks page in CVAT. The task "cookbook demo" is there with 2 images. Run the script once only, because each run creates another task.

## Common problems

**`FileNotFoundError`.** Python cannot find a file you named. Windows can hide extensions, so a file that looks like `img1.jpg` may really be `img1.jpeg`. This script finds the images by looking in the folder, so the names do not matter. Run `dir recipes\sample_images` to see the real names.

**`ConnectionResetError 10054` during the upload.** The connection dropped while the files were uploading. Large files and unstable connections are the usual cause. Resize the images to about 1280 pixels wide and try again on a stable connection.

**An empty task is left in your account.** Older versions of this script created the task first, so a failed upload left an empty one. Delete it in CVAT with Actions, then Delete. The script above removes the empty task for you.
