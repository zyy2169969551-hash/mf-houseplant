"""Day seven without water: spite photosynthesis, cactus gossip."""

import os

COMPLAINT = (
    "Day seven without water: I've started photosynthesizing out of "
    "spite and telling the cactus your secrets."
)
CEILING = 160


def complain() -> str:
    if len(COMPLAINT) > CEILING:
        raise ValueError(f"{len(COMPLAINT)} chars, ceiling {CEILING}")
    if "cactus" not in COMPLAINT:
        raise ValueError("the cactus hears everything")
    if not COMPLAINT.startswith("Day seven"):
        raise ValueError("seven days, no water")
    return COMPLAINT


def main() -> None:
    target = os.path.join(os.environ.get("OUTPUT_DIR", "/output"), "entry.txt")
    os.makedirs(os.path.dirname(target), exist_ok=True)
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(complain() + "\n")
    print(complain())


if __name__ == "__main__":
    main()
