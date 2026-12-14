#!/usr/bin/env python3
"""Write one reusable AI-video character-lock formula to entry.txt.

Offline, standard library only, deterministic. The output directory is
taken from MAKEFUN_OUTPUT_DIR, then OUTPUT_DIR, then /output.
"""

import os

FORMULA = """LOCKED LOOK — BRAM, CLOCKWORK GARDENER
1 BIBLE: Bram=round brass robot,3 heads tall,1 teal eye-lens#0E7C86,copper dome#B87333,cream apron#F3E5C3,green scarf#2E7D32,3-finger hands,back key. Sheet:front/side/back,6 expressions,4 poses,flat light=ref+hex palette.
2 SHOT: "[anchors verbatim]+[action]+35mm eye-level push-in+warm window light+claymation matte; neg:extra fingers,new outfit,text,morphing face,photoreal."
3 LOCK: seed4217,image-to-video from sheet crop,LoRA/adapter0.8,ref0.85,denoise0.35,CFG6; apron/scarf/key+greenhouse fixed; end frame N=start N+1,0.3s crossfade.
4 SOUND: 1 voice clone,warm baritone,-2st,150wpm,0.4s pauses; ≤12 words/5s,lip-sync visemes,mouth shut m/b/p; dialogue-16LUFS,music-20,SFX-14,ambience-28.
5 QC: reject if eye/scarf/fingers drift; deflicker,interpolate pans 24→48fps,upscale2x 1080x1920,H.264 CRF18,AAC192k.
6 FIX: drift→ref0.9,denoise0.25; flicker→seed/CFG lock; bad lips→shorten+re-sync; warped hands→tighter crop,neg hands."""


def output_dir():
    # First non-empty override wins; a leading ~ is expanded so a
    # hand-set environment variable behaves like a shell path.
    for name in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        value = os.environ.get(name, "").strip()
        if value:
            return os.path.expanduser(value)
    return "/output"


def main():
    text = FORMULA.strip()
    if not 1 <= len(text) <= 1000:
        raise SystemExit(f"formula length {len(text)} outside 1..1000")
    folder = output_dir()
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text + "\n")
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass
    print(path)


if __name__ == "__main__":
    main()
