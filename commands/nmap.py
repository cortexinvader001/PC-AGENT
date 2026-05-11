import subprocess

def runNmap(x):
    args = x.get("args",[])
    params = x.get("params")
    
    result = subprocess.run(
    ["sdcard/PC-AGENT/package/nmap", f"{[a for a in args]}", params],
    capture_output=True,
    text=True
)
    return {
      "cmd": "nmap",
      "output": result.stdout,
      "msg":"Scan successful"
    }