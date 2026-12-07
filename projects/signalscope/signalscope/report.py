"""Build a portable report with no CDN, server or tracking requests."""

import json
from pathlib import Path


def render_report(groups, dataset_label):
    template = (Path(__file__).parent / "dashboard.html").read_text(encoding="utf-8")
    # Escape HTML-sensitive characters before putting JSON inside a script.
    payload = json.dumps({"groups": groups, "label": dataset_label}, ensure_ascii=True)
    payload = payload.replace("&", "\\u0026").replace("<", "\\u003c").replace(">", "\\u003e")
    return template.replace("__REPORT_DATA__", payload)
