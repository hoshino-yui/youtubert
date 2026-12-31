import dataclasses
import datetime
import json
import multiprocessing
import re
import os.path
from pathlib import Path


def comment_is_song_list(text):
    return "\n" in text and len(re.findall(r"\d:\d\d", text)) > 1


def clean_filename(filename):
    return re.sub(r'[/\\<>:|?*"]', '', filename)


def create_and_write_file(filename):
    Path(os.path.dirname(filename)).mkdir(parents=True, exist_ok=True)
    return Path(filename).open('w')


def videos_to_json_string(videos):
    return json.dumps([dataclasses.asdict(v) for v in videos], indent=2, ensure_ascii=False, default=str)


def parallel_process(func, items):
    WORKERS = 1
    with multiprocessing.Pool(processes=WORKERS) as pool:
        return pool.map(func, items)


def now():
    return datetime.datetime.now(datetime.UTC)


def minus_days(timestamp, days):
    return timestamp - datetime.timedelta(days=days)
