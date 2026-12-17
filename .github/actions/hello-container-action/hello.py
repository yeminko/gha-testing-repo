import datetime
import os
from pathlib import Path

name = os.environ.get("INPUT_WHO_TO_GREET", "World")
message = f"Hello {name}!"
print(message)

github_output = os.environ.get("GITHUB_OUTPUT")
if github_output:
    with Path(github_output).open("a", encoding="utf-8") as f:
        f.write(f"greeting={message}\n")

now = datetime.datetime.now(datetime.timezone.utc).isoformat()
print(f"Time: {now}")