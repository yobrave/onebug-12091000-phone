import json, os, pathlib, sys

BOUNTY = "u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef"
CEILING = 200
NAME = "entry.txt"


def pull(path):
    blob = pathlib.Path(path).read_bytes()
    return blob.decode("utf-8").strip()


def screen(text):
    problems = []
    if len(text) == 0:
        problems.append("empty")
    if len(text) > CEILING:
        problems.append("oversize:%d" % len(text))
    return problems


def emit(text):
    root = os.environ.get("MAKEFUN_OUTPUT_DIR") or "out"
    pathlib.Path(root).mkdir(parents=True, exist_ok=True)
    pathlib.Path(root, NAME).write_bytes(text.encode("utf-8"))


def main():
    entry = pull(pathlib.Path(__file__).resolve().parent / NAME)
    issues = screen(entry)
    assert "\n" not in entry, "entry must stay a single line"
    assert not issues, "entry failed: " + ", ".join(issues)
    emit(entry)
    summary = {"bounty": BOUNTY, "chars": len(entry), "ceiling": CEILING, "single_line": True, "staged": True}
    print(json.dumps(summary))


if __name__ == "__main__":
    sys.exit(main())
