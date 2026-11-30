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