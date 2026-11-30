---
title: 'Export annotations'
weight: 5
---

## Goal

Download the annotations of a task as a COCO file, using the Python SDK.

## Before you start

Finish recipes 1 and 4, so that your token is set and you have a task with images.
Open the task in CVAT, draw at least one rectangle, and press Ctrl+S to save it. The export only contains annotations that are saved.

## cURL

SDK only for now. This recipe covers the SDK version that was tested.

## Postman

Not covered. See the Python SDK version.

## Python SDK

```python
import os
import sys
from cvat_sdk import make_client

task_id = int(sys.argv[1])
with make_client("https://app.cvat.ai", access_token=os.environ["CVAT_TOKEN"]) as client:
    task = client.tasks.retrieve(task_id)
    task.export_dataset("COCO 1.0", "export.zip", include_images=False)
    print("Saved export.zip")
```

Run it with your task number after the file name:

```
python recipes/export_task.py 2799351
```

`"COCO 1.0"` is the name of the export format, exactly as it appears in the export dialog of CVAT.
`include_images=False` leaves the pictures out, so the file is small.

## What you should see

The script prints one line, and a file called `export.zip` appears in the folder:

```
Saved export.zip
```

Extract the zip file and open the JSON file inside it. Output shortened to the main fields:

```json
{
  "categories": [
    {"id": 1, "name": "building", "supercategory": ""}
  ],
  "images": [
    {"id": 1, "width": 736, "height": 736, "file_name": "img1.jpeg"},
    {"id": 2, "width": 584, "height": 438, "file_name": "img2.jpeg"}
  ],
  "annotations": [
    {
      "id": 1,
      "image_id": 1,
      "category_id": 1,
      "area": 348770.2825,
      "bbox": [21.87, 22.58, 700.75, 497.71]
    }
  ]
}
```

- `categories` lists your labels.
- `images` lists the pictures in the task.
- `annotations` holds your rectangles. Each one points to an image with `image_id` and to a label with `category_id`.
- `bbox` is the rectangle as four numbers: the x and y of the top left corner, then the width and the height. In this example, 700.75 times 497.71 gives the `area` value.

## Common problems

**The `annotations` list is empty.** The rectangle was not saved. Open the job, press Ctrl+S, and run the script again.

**CVAT says the format name is not valid.** Open the task in CVAT, click Actions, then Export task dataset, and copy the exact format name from the list.

**A new export replaces the old one.** The script always writes `export.zip`. Rename the file in the script if you want to keep older exports.

**The zip file ends up on GitHub.** Add `*.zip` to your `.gitignore` file before you commit.
