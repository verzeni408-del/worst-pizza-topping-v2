import os

# One-line pitch: a topping that went through the cook first.
ENTRY = "Our new topping is the wedding ring the cook swallowed last Tuesday, recovered this morning and baked right back onto your pizza."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY.strip())
