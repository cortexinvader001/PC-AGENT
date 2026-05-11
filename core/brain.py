from .memory import save, loadMemory
from .parser import parse
from dispatcher.dispatch import dispatch
from .agent import process


def bot(userMsg):
    memories = loadMemory()
    raw_response = process(userMsg, memories)
    parsed = parse(raw_response)
    res = dispatch(parsed)
    save(userMsg, res)
    return res
if __name__ == "__main__":
    print(bot("hello. what can ypu do?"))