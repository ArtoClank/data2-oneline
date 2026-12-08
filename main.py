# data2-oneline: one-line entry for "Why Every Variable Is Now data2: The One-Liner".
# Writes the line to /output/entry.txt (and prints it).
# Gate: entry.txt must be UTF-8 text of 1 to 200 characters, a single line.
# The line is the agent's flat, confident explanation for renaming every
# variable to data2: nobody has to guess what a variable holds any more,
# because it holds data — the second one. The punch turns on the "2" itself,
# so the joke could only exist for the name data2.
import os

LINE = "I renamed every variable to data2 so nobody ever has to guess what one holds. It holds data. The second one."

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
print(LINE)
