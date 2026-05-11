import os

def list_dir(target, args):
    path = target or "."
    try:
        return "\n".join(os.listdir(path))
    except Exception as e:
        return str(e)


def read_file(target, args):
    try:
        with open(target, "r") as f:
            return f.read()
    except Exception as e:
        return str(e)


def make_dir(target, args):
    try:
        os.mkdir(target)
        return "Directory created"
    except FileExistsError:
        return "DIRECTORY_EXISTS"
    except Exception as e:
        return str(e)


def change_dir(target, args):
    try:
        os.chdir(target)
        return f"Changed directory to {target}"
    except Exception as e:
        return str(e)


def create_file(target, args):
    try:
        if os.path.exists(target):
            return "FILE_ALREADY_EXISTS"

        content = args[0] if args else ""

        with open(target, "w") as f:
            f.write(content)

        return "File created"
    except Exception as e:
        return str(e)


def find_file(target, args):
    try:
        if not args:
            return "NO_SEARCH_TERM"

        name = args[0]
        matches = []

        for root, dirs, files in os.walk(target or "."):
            for file in files:
                if name in file:
                    matches.append(os.path.join(root, file))

        return "\n".join(matches) if matches else "NOT_FOUND"
    except Exception as e:
        return str(e)

ACTIONS = {
    "ls": list_dir,
    "cd": change_dir,
    "cat": read_file,
    "mkdir": make_dir,
    "create": create_file,
    "find": find_file,
}

def file(data):
    try:
        args = data.get("args", [])
        target = data.get("params", "")

        if not args:
            return {
                "cmd": "files",
                "output": "",
                "msg": "NO_ACTION"
            }

        action = args[0]
        rest = args[1:]

        if action not in ACTIONS:
            return {
                "cmd": "files",
                "output": "",
                "msg": "INVALID_ACTION"
            }

        result = ACTIONS[action](target, rest)

        return {
            "cmd": "files",
            "output": result,
            "msg": "OK"
        }

    except Exception as e:
        return {
            "cmd": "files",
            "output": "",
            "msg": str(e)
        }