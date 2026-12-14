"""Lock the Character, Lock the Look - entry program.

Writes one reusable AI-video character-consistency formula (<=1000 chars)
to ENTRY_OUT/entry.txt, falling back to /output/entry.txt, then ./entry.txt.
Pure standard library, deterministic.
"""
import os

ENTRY = (
    "CHARACTER: 'Theo, square jaw, ginger curls, hazel eyes, denim jacket "
    "#355C8A, striped tee, khaki cargos, 4.5 heads, chunky 2D' sheet "
    "front/3-4/side/back, 6 expressions, 4 poses, white bg. SHOT TEMPLATE: "
    "'[anchors verbatim], [one action], [wide/medium/close+camera move], "
    "[lighting], [same-palette setting], seed 2468' NEGATIVE: "
    "'hair/outfit/age change, extra fingers, face morph, text, watermark.' "
    "CONTINUITY: sheet ref 0.8, LoRA/adapter if available, fixed seed "
    "family, wardrobe/props/background locked, last-frame bridge, cut on "
    "movement, 3-5s shots. VOICE: clone once (warm male, 128Hz, 145wpm), "
    "same preset, <=12 words, 0.3s pauses, lip-sync to locked audio; "
    "ambience -24dB, music -18dB ducked, SFX on action frame. FINISH: "
    "upscale 2x 1080x1920, interpolate 24fps, deflicker, inpaint "
    "hands/edges, colour-match; H.264 12Mbps AAC 192kbps -14 LUFS. "
    "FIX: drift=ref up; outfit=anchors first; flicker=motion down; "
    "lips=shorten, re-sync. One sheet, one seed, one voice: Theo stays Theo."
)


def output_path():
    entry_out = os.environ.get("ENTRY_OUT")
    if entry_out:
        return os.path.join(entry_out, "entry.txt")
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    return os.path.join(os.getcwd(), "entry.txt")


def main():
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    path = output_path()
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
