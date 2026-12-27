import os

MESSAGE = "My canopy filled with rain like a barrel, tipped deliberately, and dumped it all down my owner's back—professional-grade storm redistribution."

assert len(MESSAGE) <= 200, f"MESSAGE too long: {len(MESSAGE)} chars"
assert "\n" not in MESSAGE, "MESSAGE contains newline"

print(MESSAGE, end="")

output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "")
if output_dir:
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(MESSAGE)