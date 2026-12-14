from pathlib import Path

ENTRY = """TILLY TAPE-LOCK: same girl always.
1 SHEET: front/3-4/profile/back+6 faces+4 poses. Anchors:3.5 heads,copper bob+teal left streak,amber eyes,7 freckles,gap tooth,mustard coat#E8A317,red scarf,teal boots,brass key. No mirror/age/restyle.
2 SHOT:[anchors]+[action/face]+[35mm eye-level slow push]+[left light]+[gouache,clean line]+[place/props]. Neg:extra digits,new outfit,hair/eye change,text,morph.
3 LOCK:sheet ref .75-.90/shot;seed=base+shot#;LoRA/adapter .65 if any;lock wardrobe/key/bg;start=prev last frame;match eyeline/direction;cut on action;6f dissolve=time jump.
4 SOUND:1 voice ID,pitch+2st,rate.96;<=14 words/line,2.2w/s,.25s breaths;voice-first phoneme lip-sync(M/B/P shut,A/E/O open);dialogue/music/amb -14/-20/-28LUFS;SFX on contact,duck music6dB.
5 FINISH:720p,keep anchor-true takes;deflicker,inpaint hands/face,12->24fps,2x upscale1080x1920;H.264 CRF16,AAC192k,-14LUFS.
6 FIX:drift=ref+.10/motion-.10;outfit=paste anchors;lip lag=audio+-2f;flicker=lock seed/bg+deflicker first."""


def main() -> None:
    if not 1 <= len(ENTRY) <= 1000:
        raise ValueError(f"entry must be 1-1000 characters, got {len(ENTRY)}")
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
