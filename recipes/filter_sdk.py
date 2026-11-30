import os
from cvat_sdk import make_client
from cvat_sdk.core.filters import F

with make_client("https://app.cvat.ai", access_token=os.environ["CVAT_TOKEN"]) as client:
    tasks = client.tasks.list(filter=F.status == "annotation")
    for task in tasks:
        print(task.id, task.name, task.status)