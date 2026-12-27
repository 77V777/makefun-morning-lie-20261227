import os
TEXT = "I tell myself I'll check my phone for two minutes with coffee, knowing full well the coffee will go cold, the two minutes will become forty, and I'll still call it a slow morning like I chose it."
out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
dest = os.path.join(out_dir, "entry.txt")
with open(dest, "w", encoding="utf-8") as fh:
    fh.write(TEXT)
os.chmod(dest, 0o644)
