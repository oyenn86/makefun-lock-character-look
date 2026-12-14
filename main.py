#!/usr/bin/env python3
"""Entry program for make.fun bounty
u-jackxyz72-lock-the-character-lock-the-look-5384e976
("Lock the Character, Lock the Look", $2, winner only).

The brief asks for one reusable AI-video formula, at most 1000 characters,
that keeps an original animated character recognisable in every shot and
keeps one voice throughout, concrete enough for another creator to run end
to end. The judge compares formulas head to head on character consistency,
sound and lip-sync, visual quality, reusability and clarity.

Design: the formula is built from labelled blocks, one per judge criterion,
so nothing the brief names is left implicit:

  header   the deliverable shape (60 seconds, six 10-second shots)
  1        identity anchors + reference sheet + verbatim anchor block
  2        continuity defaults (fixed seed, same ref image, LoRA weight,
           wardrobe/props/palette, match-cut transitions)
  3        the shot prompt template with slots and a negative prompt
  4        voice profile, dialogue timing, lip-sync, ambience/SFX/music
  5        finish: upscale, interpolation, deflicker, drift repair, export
  CHECK    troubleshooting: compare first/last shot, re-roll rule

Every rule carries a number or a checkable default (seed 4177, LoRA 0.7,
140 wpm, -24 dB, 2x upscale, 24 fps, 1080p H.264) instead of general
advice, because the character budget rewards density. The character is
original: Mira, 9, copper bob with a yellow clip, freckles, teal overalls,
red boots, head-to-body ratio 1:3.

Stdlib only, deterministic, no network. Writes the formula to
/output/entry.txt with no trailing newline and echoes it to stdout.
"""

from pathlib import Path

# Identity anchors: the exact descriptors pasted into every shot prompt.
# Changing any of them mid-story is what makes a character drift, so the
# formula treats this block as immutable text, never redescribed.
MIRA_ANCHOR = (
    "Mira, 9 \u2014 round face, copper bob + yellow clip, freckles, "
    "teal overalls, red boots, head:body 1:3"
)

# Continuity defaults, fixed across all six shots.
SEED = 4177
LORA_WEIGHT = 0.7

# Sound defaults: one voice, one pace, ambience tucked under dialogue.
VOICE_WPM = 140
AMBIENCE_DB = -24

BLOCKS = [
    "LOCK-THE-LOOK FORMULA: 60-sec story, 6 shots of 10 sec.",
    # 1: character lock — anchors, reference sheet, verbatim reuse.
    f"1 CHARACTER LOCK: {MIRA_ANCHOR}. Ref sheet: "
    "front/side/back + happy/sad/determined. Paste her anchor block verbatim "
    "into EVERY shot prompt; never redescribe her.",
    # 2: continuity — same seed/ref/LoRA/wardrobe, match-cut transitions.
    f"2 CONTINUITY: seed {SEED} fixed; same ref image + LoRA {LORA_WEIGHT} "
    "in every shot; same wardrobe, props and palette per scene; match-cut "
    "on the action between shots.",
    # 3: shot template — character/action/camera/light/style slots + NEG.
    "3 SHOT TEMPLATE: '[Mira anchor], [action], [camera], [light], soft-3D "
    "warm style; NEG: morph, extra limbs, drift'. One action + one line "
    "per shot.",
    # 4: voice and sound — one voice ID, record first, lip-sync, levels.
    f"4 VOICE + SOUND: one voice ID, bright, {VOICE_WPM} wpm; record all "
    f"lines first; lip-sync phoneme by phoneme; ambience {AMBIENCE_DB} dB; "
    "SFX on action beats; music swells only at the turn.",
    # 5: finish — upscale, interpolate, deflicker, repair, export spec.
    "5 FINISH: upscale 2x, interpolate to 24 fps, deflicker, repair drift "
    "shot by shot; export 1080p H.264, 24 fps.",
    # Troubleshooting: first-vs-last comparison with a concrete re-roll rule.
    "CHECK: shot 1 vs 6 \u2014 same face? same voice? no drift? "
    "No = re-roll that shot, seed +1.",
]

ENTRY = "\n".join(BLOCKS)

# The competition gate for /output/entry.txt.
GATE_MIN, GATE_MAX = 1, 1000
EXPECTED_BLOCKS = 7  # header + five steps + CHECK


def build_entry() -> str:
    """Return the formula, enforcing the 1-1000 character gate."""
    if len(BLOCKS) != EXPECTED_BLOCKS:
        raise ValueError(f"{len(BLOCKS)} blocks, expected {EXPECTED_BLOCKS}")
    if not GATE_MIN <= len(ENTRY) <= GATE_MAX:
        raise ValueError(f"entry is {len(ENTRY)} chars, gate is 1-1000")
    return ENTRY


def main() -> None:
    text = build_entry()
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
