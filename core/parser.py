import json

def parse(x):
    try:
        Y = json.loads(x)

        args = Y.get("args", [])
        if isinstance(args, str):
            args = [args]

      
        if "actions" in Y:
            return {
                "actions": Y["actions"],
                "msg": Y.get("msg", "")
            }

        
        return {
            "cmd": Y.get("cmd", "none"),
            "params": Y.get("params", ""),
            "args": args,
            "msg": Y.get("msg", "")
        }

    except Exception:
        return {
            "cmd": "none",
            "params": "",
            "args": [],
            "msg": "PARSE_FAILED"
        }