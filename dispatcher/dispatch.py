from commands.nmap import runNmap
from commands.news import runNews
from commands.whois import runWhois
from commands.file import file
from commands.curl import curl

COMMANDS = {
    "nmap": runNmap,
    "files": file,
    "whois": runWhois,
    "news": runNews,
    "curl": curl
}


def dispatch(x):
    results = []

    
    if isinstance(x, dict) and "actions" in x:
        actions = x["actions"]
    else:
        actions = [x]

    for item in actions:
        cmd = item.get("cmd")

        
        if cmd == "none":
            results.append({
                "cmd": "none",
                "output": "",
                "msg": item.get("msg", "")
            })
            continue

    
        if cmd not in COMMANDS:
            results.append({
                "cmd": "none",
                "output": "",
                "msg": "COMMAND_NOT_FOUND"
            })
            continue

      
        try:
            res = COMMANDS[cmd](item)
            results.append(res)
        except Exception as e:
            results.append({
                "cmd": cmd,
                "output": "",
                "msg": str(e)
            })

  # I was thinking results should not be a list....
    return {
        "results": results
    }