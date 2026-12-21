import os

# The cat was testing gravity; the mug failed. One line, at most 280 characters.
LINE = "I didn't knock it over, I promoted it to the floor — gravity signed the paperwork, I merely witnessed the ceremony."

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
print(LINE)
