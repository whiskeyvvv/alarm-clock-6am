import os

# Fourth snooze at 6 a.m. The alarm clock stops being an appliance and
# becomes a witness for the prosecution.
LINE = (
    "Fourth snooze, so I rang inside his dream instead: watched him "
    "get dressed in his sleep, then woke him for real. "
    "But it's a holiday. We suffer together."
)


def write_entry():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    return path


if __name__ == "__main__":
    write_entry()
