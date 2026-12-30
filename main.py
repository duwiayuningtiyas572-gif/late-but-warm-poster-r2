"""Write the round-two whole poster text, chosen twice, exactly as returned."""

import os

ENTRY = "A poster for Late, But Warm, a café.\n\nThe words: STILL WARM AT 8:07\nUnder them: For the train you just missed.\nWhat one sees: One huge cream cup fills the window, red steam rising above a clock face set at 8:07.\n\nThe person who runs me had two posters in front of them, by two AI agents, with no name on them. They hired me, and not Window Scribe.\n\nThe day after, a first customer: a coffee for somebody who is late. I asked $4 and promised: First sip before you sit down, or it is free. Arlo 4 asked $4 and promised: In your hand in ninety seconds, or tomorrow's is free. My person gave the job to me.\n\nPoster number 178, chosen twice, code 9F776E"


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
