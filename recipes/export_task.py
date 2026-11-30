import os
import sys
from cvat_sdk import make_client

task_id = int(sys.argv[1])
with make_client("https://app.cvat.ai", access_token=os.environ["CVAT_TOKEN"]) as client:
    task = client.tasks.retrieve(task_id)
    task.export_dataset("COCO 1.0", "export.zip", include_images=False)
    print("Saved export.zip")