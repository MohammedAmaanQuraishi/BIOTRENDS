import uuid
import json
import os

OUTPUT_DIR = "outputs"

def create_job():
    job_id = str(uuid.uuid4())
    return job_id


def save_result(job_id, data):
    os.makedirs(OUTPUT_DIR, exist_ok=True)

    with open(f"{OUTPUT_DIR}/{job_id}.json", "w") as f:
        json.dump(data, f)


def load_result(job_id):
    try:
        with open(f"{OUTPUT_DIR}/{job_id}.json") as f:
            return json.load(f)
    except:
        return None