import os

ENTRY = (
    "LOCK:Pippa9,round face,amber eyes,black bob+red bow,teal overalls,yellow boots,4-head tall.\n"
    "1 SHEET:front/side/back/3-4+neutral/joy/fear/angry/shock/sleep,grey,teal/red/yellow;save hero+face crop.Anchor:'Pippa,round face,amber eyes,black bob,red bow,teal overalls,yellow boots,flat2D'.\n"
    "2 SHOT:'[anchor],[action],[place/props],[wide/med/close],35mm,light left,outline' Neg:'other child,hair/outfit change,6 fingers,photoreal,text'.\n"
    "3 LOCK:seed4242,char-ref.85,face-ref.7;LoRA20imgs(rank16,1500st)/IP-Adapter if supported;wardrobe/props/bg fixed;last frame=next first,match-cut action,.3s fade=time-skip only.\n"
    "4 SOUND:1 cloned voice(girl,bright,150wpm,+2st)fixed;<=14w/4s,.4s pauses;voice first,lip-sync wav,mouth opens vowels;ambience-28dB,music-20 duck-6,SFX on action.\n"
    "5 QC:reject bow/boots/eye drift,hands!=5;deflicker+temp denoise,inpaint,upscale2x1080p,12->24fps,H264CRF18,AAC192k,-14LUFS.\n"
    "FIX:face drift ref.9/denoise.45;outfit morph anchor+neg,reseed;lip lag-80ms;flicker lock seed/bg."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
