import json

def load_json_file(file_path: Path) -> dict:
    with file_path.open('r') as f:
        return json.load(f)