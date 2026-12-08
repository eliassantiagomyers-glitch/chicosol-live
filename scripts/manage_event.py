import datetime
import json
import os
import pathlib
import re
import sys

action = os.environ["ACTION"]
slug = re.sub(r"[^a-z0-9]+", "-", os.environ.get("SLUG", "").lower()).strip("-")
title = os.environ.get("TITLE", "").strip()
now = datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds")

path = pathlib.Path("events.json")
data = json.loads(path.read_text()) if path.exists() else {"active": None, "events": {}}


def end(name):
    if name and name in data["events"]:
        data["events"][name]["status"] = "ended"
        data["events"][name]["ended"] = now


if action == "start":
    if not slug:
        sys.exit("A short name is required to start an event.")
    if data.get("active") != slug:
        end(data.get("active"))
    event = data["events"].setdefault(slug, {"started": now})
    event["title"] = title or event.get("title") or slug
    event["status"] = "live"
    event.pop("ended", None)
    data["active"] = slug
else:
    end(data.get("active"))
    data["active"] = None

path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n")
