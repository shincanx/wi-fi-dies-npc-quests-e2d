"""NPCs With No Quests — a one-sentence backup plan for when the Wi-Fi dies."""

import os

ENTRY_TEXT = (
    "When the Wi-Fi dies, my family drifts out of their rooms like NPCs "
    "with no quests left, so I hand out chores before anyone despawns."
)


def main() -> None:
    """Write the final entry text to entry.txt in the output directory."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
