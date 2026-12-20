import os

ENTRY = "Can't come in: I sneezed so hard my voice filed for workers' comp, and my thermometer is holding out for a raise before it'll confirm the fever."

def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    os.chmod(path, 0o644)

if __name__ == "__main__":
    main()
