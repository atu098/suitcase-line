"""One line spoken by a suitcase right after the trip."""

import os

# Draft notes:
# 1. The voice has to be the suitcase itself, not the traveller confessing.
# 2. A generic airport complaint would lose, so the grievance needs a body.
# 3. Being sat on to force the zip shut is something only luggage endures.
# 4. That image also proves the overpacking without saying "overpacked".
# 5. Five unworn outfits is specific enough to picture and hard to deny.
# 6. Almost every traveller has packed clothes that never left the case.
# 7. The second half moves home, where the neglect usually gets worse.
# 8. Left by the door is the familiar post-trip abandonment scene.
# 9. A week gives the delay a number instead of a vague "ages".
# 10. "Still holding them" keeps the suitcase doing the work at the end.
# 11. The sentence accuses through facts, with no name-calling needed.
# 12. Deadpan suits it better than a punchline or an exclamation mark.
# 13. No stage directions, no wink, and no explanation after the line.
# 14. Souvenirs were cut because the unworn outfits already carry the joke.
# 15. A damp swimsuit was tempting but would crowd a second grievance in.
# 16. Two beats are enough: forced shut before, forgotten after.
# 17. The wording stays compact so the final image lands cleanly.
# 18. It should read like something muttered from beside the front door.

LINE = (
    "You sat on me to zip in five outfits you never wore, "
    "and a week later I'm still by the door, holding them."
)


def main() -> None:
    # Gate self-check: UTF-8 text, one line, 1-160 characters, not blank.
    assert LINE.strip(), "entry must not be blank"
    assert "\n" not in LINE and "\r" not in LINE, "entry must be one line"
    assert 1 <= len(LINE) <= 160, f"entry length {len(LINE)} outside 1-160"
    LINE.encode("utf-8")  # raises if the line is not encodable as UTF-8

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
