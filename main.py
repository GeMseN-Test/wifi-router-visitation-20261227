import os

# 80 MB is exactly 1% of 8 GB: the router keeps it for visitation rights.
ENTRY = (
    "I cut Wi-Fi at 99% of your 8 GB offline game. You said you "
    "wouldn't need me once it ran, so I'm keeping 80 MB for "
    "visitation rights."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
