import os
from cvat_sdk import make_client

with make_client("https://app.cvat.ai", access_token=os.environ["CVAT_TOKEN"]) as client:
    me = client.users.retrieve_current_user()
    print(me.id, me.username)