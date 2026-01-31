import json

def load_policy():
    with open("config/sensitive_paths.json") as f:
        return json.load(f)

def is_sensitive(file_path, policy):
    return any(file_path.startswith(p) for p in policy["sensitive_directories"])

def is_restricted_extension(file_path, policy):
    return any(file_path.endswith(ext) for ext in policy["restricted_extensions"])
