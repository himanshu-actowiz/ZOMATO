import os
import json
import gzip


def read_normal_files(path: str):
    files = os.listdir(path)

    for file in files:
        file_name = os.path.join(path, file)

        if file.endswith(".json"):
            try:
                file_read = open(file_name, encoding="utf-8").read()
                yield json.loads(file_read)
            except:
                continue