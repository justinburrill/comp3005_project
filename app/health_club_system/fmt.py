import sys

def fmt_column_name(name: str) -> str:
    return name.title().replace("_", " ")

def ensure_ending(string: str, ending: str) -> str:
    if string.endswith(ending):
        return string
    else:
        return string + ending

def TODO():
    print("TODO")
    sys.exit(1)
