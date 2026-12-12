#!/usr/bin/env python3
"""One-command FlippedStat video build: verify -> Manim render -> TTS (preview) ->
assemble -> captions/chapters/thumbnail/manifest/QA automated checks.
Usage: .venv/bin/python build_video.py <video_id> [--quality preview|final] [--skip-tts]
Preview = 854x480; final delivery = 1280x720 (Kan low-res web decision 2026-12-11), both 30fps. TTS is intended final voice; public release pending Kan."""
import argparse, csv, hashlib, json, pathlib, re, subprocess, sys, textwrap
ROOT = pathlib.Path(__file__).parent
SCENES = {"T7_3_clt": "clt.py", "T7_6_coverage": "coverage.py", "T5_10_two_conditionals": "two_conditionals.py"}
def scene_file(vid, vdir):
    if vid in SCENES: return SCENES[vid]
    files=sorted((vdir/"scenes").glob("*.py"))
    assert len(files)==1, f"{vid}: expected exactly one scene .py, found {files}"
    return files[0].name

def run(cmd, **kw):
    print("+", " ".join(map(str, cmd))); subprocess.run(cmd, check=True, **kw)

def sha(p): return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()
def dur(p):
    out = subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",str(p)])
    return float(out.strip())
def ts(s):
    h=int(s//3600); m=int(s%3600//60); sec=s%60
    return f"{h:02d}:{m:02d}:{sec:06.3f}"

def main():
    ap=argparse.ArgumentParser(); ap.add_argument("video_id")
    ap.add_argument("--quality",choices=["preview","final"],default="preview")
    ap.add_argument("--skip-tts",action="store_true"); a=ap.parse_args()
    vid=a.video_id; vdir=ROOT/"videos"/vid
    assert vdir.exists(), f"unknown video {vid}"
    py=str(ROOT/".venv"/"bin"/"python"); manim=str(ROOT/".venv"/"bin"/"manim")
    # 1 verify
    run([py, str(vdir/"verify"/"compute.py")])
    beats=list(csv.DictReader(open(vdir/"beats.csv")))
    total=sum(float(b["duration_s"]) for b in beats)
    # 2 render silent animation
    res = "854,480" if a.quality=="preview" else "1280,720"
    media=vdir/"render"/f"media_{a.quality}"
    # seed Tex cache from preview (no latex binary; new MathTex needs cache)
    import shutil
    for src in (vdir/"render"/"media_preview").rglob("Tex"):
        dst=media/"Tex"; dst.mkdir(parents=True,exist_ok=True)
        for f in src.iterdir():
            if f.is_file() and not (dst/f.name).exists(): shutil.copy2(f,dst/f.name)
    run([manim,"render","--format=mp4","--fps","30","--resolution",res,
         "--media_dir",str(media), str(vdir/"scenes"/scene_file(vid,vdir)), vid], cwd=ROOT)
    cands=sorted(media.rglob(f"{vid}.mp4"),key=lambda x:x.stat().st_mtime,reverse=True)
    stem=pathlib.Path(scene_file(vid,vdir)).stem
    silent=next((c for c in cands if c.parent.name==stem),cands[0])
    sdur=dur(silent); print(f"silent render {sdur:.1f}s vs planned {total:.1f}s")
    # 3 TTS per beat (cached; preview only)
    audio_parts=[]
    for b in beats:
        mp3=vdir/"audio"/f"{b['beat_id']}.mp3"
        if not a.skip_tts and b["narration"].strip() and not mp3.exists():
            run(["/opt/hatch/bin/tts","speak","--language","en","--speed",str(b.get("tts_speed") or 85),"--output",str(mp3),"--text-stdin"],
                input=b["narration"].encode())
        audio_parts.append(mp3)
    # 4 assemble: pad each beat audio to beat duration, concat; pad/trim video to total
    segdir=vdir/"render"/"segments"; segdir.mkdir(exist_ok=True)
    segs=[]
    for b,mp3 in zip(beats,audio_parts):
        seg=segdir/f"{b['beat_id']}.wav"; d=float(b["duration_s"])
        if seg.exists() and mp3.exists() and seg.stat().st_mtime>=mp3.stat().st_mtime:
            pass
        elif mp3.exists():
            ad=dur(mp3)
            if ad>d+0.3: print(f"WARNING {b['beat_id']} audio {ad:.1f}s > beat {d:.1f}s (will overflow into silence check)")
            run(["ffmpeg","-y","-v","error","-i",str(mp3),"-af",f"apad,atrim=0:{d},loudnorm=I=-16:TP=-1:LRA=11","-ar","48000",str(seg)])
        else:
            run(["ffmpeg","-y","-v","error","-f","lavfi","-i","anullsrc=r=48000:cl=mono","-t",str(d),str(seg)])
        segs.append(seg)
    concat=segdir/"concat.txt"; concat.write_text("".join(f"file '{s}'\n" for s in segs))
    narration=vdir/"audio"/"narration.wav"
    run(["ffmpeg","-y","-v","error","-f","concat","-safe","0","-i",str(concat),"-c","copy",str(narration)])
    # synthesized sound-design stem (separate, removable; Kan extra comment 23:00)
    mixed=narration
    if (vdir/"audio"/"SOUND_DESIGN").exists():
        sys.path.insert(0,str(ROOT))
        from fs_manim.sound import generate as gen_sound
        stem=vdir/"audio"/"sound_design.wav"
        gen_sound(total, beats, stem)
        mixed=vdir/"audio"/"mixed.wav"
        # duck ambient/Foley under narration (Kan defect list v4: audible bed, speech clear)
        run(["ffmpeg","-y","-v","error","-i",str(narration),"-i",str(stem),
             "-filter_complex","[0:a]asplit=2[n][key];[1:a]volume=1.0[s];[s][key]sidechaincompress=threshold=0.02:ratio=5:attack=15:release=450:makeup=1[duck];[n][duck]amix=inputs=2:duration=first:dropout_transition=0:normalize=0,volume=-3dB,alimiter=limit=0.79[a]",
             "-map","[a]","-ar","48000",str(mixed)])
    out=vdir/"render"/("preview.mp4" if a.quality=="preview" else "final.mp4")
    run(["ffmpeg","-y","-v","error","-i",str(silent),"-i",str(mixed),
         "-filter_complex",f"[0:v]setpts=PTS*{total/sdur:.6f},tpad=stop_mode=clone:stop_duration=2,trim=0:{total},setpts=PTS-STARTPTS,fps=30[v]",
         "-map","[v]","-map","1:a","-c:v","libx264","-pix_fmt","yuv420p","-r","30","-c:a","aac","-ar","48000",
         "-movflags","+faststart",str(out)])
    # logo overlay on title/credits plates (Manim ImageMobject broken with Pillow)
    if (vdir/"audio"/"LOGO_OVERLAY").exists():
        Wpx,Hpx=(854,480) if a.quality=="preview" else (1280,720)
        starts={}; tt=0.0
        for b in beats:
            starts[b["beat_id"]]=(tt,float(b["duration_s"])); tt+=float(b["duration_s"])
        def ypx(units): return int(Hpx/2 - units/8.0*Hpx)
        logo_w=int(Wpx*0.575)
        filt=(f"[1:v]scale={logo_w}:-1,format=rgba,fade=t=in:st={starts[beats[0]['beat_id']][0]+0.9:.2f}:d=0.8:alpha=1,"
              f"fade=t=out:st={starts[beats[0]['beat_id']][0]+starts[beats[0]['beat_id']][1]-0.9:.2f}:d=0.8:alpha=1[lg1];"
              f"[2:v]scale={logo_w}:-1,format=rgba,fade=t=in:st={starts[beats[-1]['beat_id']][0]+0.9:.2f}:d=0.8:alpha=1,"
              f"fade=t=out:st={starts[beats[-1]['beat_id']][0]+starts[beats[-1]['beat_id']][1]-0.4:.2f}:d=0.4:alpha=1[lg2];"
              f"[0:v][lg1]overlay=(W-w)/2:{ypx(-1.15)}-h/2:enable='between(t,{starts[beats[0]['beat_id']][0]:.2f},{starts[beats[0]['beat_id']][0]+starts[beats[0]['beat_id']][1]:.2f})'[v1];"
              f"[v1][lg2]overlay=(W-w)/2:{ypx(1.35)}-h/2:enable='between(t,{starts[beats[-1]['beat_id']][0]:.2f},{starts[beats[-1]['beat_id']][0]+starts[beats[-1]['beat_id']][1]:.2f})'[v]")
        tmp_out=vdir/"render"/"logo_overlay.mp4"
        logo_png=str(ROOT/"assets"/"branding"/"logo_lockup_transparent.png")
        run(["ffmpeg","-y","-v","error","-i",str(out),"-loop","1","-t",str(total),"-i",logo_png,
             "-loop","1","-t",str(total),"-i",logo_png,"-filter_complex",filt,
             "-map","[v]","-map","0:a","-c:v","libx264","-pix_fmt","yuv420p","-r","30",
             "-c:a","copy","-movflags","+faststart",str(tmp_out)])
        tmp_out.replace(out)
    # 5 captions (hand-checked against script; split <=42 chars, timing by words within beat)
    cues=[]; t=0.0
    for b in beats:
        d=float(b["duration_s"]); words=b["narration"].split()
        if not b["narration"].strip():
            t+=d; continue
        chunks=textwrap.wrap(b["narration"],width=42)
        # group chunks into cues of <=2 lines
        groups=[chunks[i:i+2] for i in range(0,len(chunks),2)]
        per=d/max(len(groups),1)
        for i,g in enumerate(groups):
            cues.append((t+i*per, t+(i+1)*per-0.05, "\n".join(g)))
        t+=d
    vtt=vdir/"captions"/"en.vtt"
    vtt.write_text("WEBVTT\n\n"+"\n\n".join(f"{ts(s)} --> {ts(e)}\n{txt}" for s,e,txt in cues)+"\n")
    # 6 chapters + thumbnail
    ch=[]; t=0.0
    for b in beats:
        ch.append(f"{ts(t)[:8]} {b['beat_id']} {b['beat_type']} (deck {b['deck_frame']})"); t+=float(b["duration_s"])
    (vdir/"render"/"chapters.txt").write_text("\n".join(ch)+"\n")
    # branding outro (2s logo card, Kan SharePoint asset) appended to output
    from PIL import Image, ImageDraw, ImageFont
    W,H=(854,480) if a.quality=="preview" else (1280,720)
    outro_img=vdir/"render"/"outro.png"
    canvas=Image.new("RGB",(W,H),(247,250,252))
    logo=Image.open(ROOT/"assets"/"branding"/"logo_lockup_transparent.png")
    lw=int(W*0.86); lh=int(logo.height*lw/logo.width)
    canvas.paste(logo.resize((lw,lh)),((W-lw)//2,(H-lh)//2-30),logo.resize((lw,lh)))
    d=ImageDraw.Draw(canvas)
    try: font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",int(H*0.055))
    except Exception: font=ImageFont.load_default()
    txt="FlippedStat"; tw=d.textlength(txt,font=font)
    d.text(((W-tw)/2,(H+lh)//2+10),txt,fill=(22,50,79),font=font)
    canvas.save(outro_img)
    outro_mp4=vdir/"render"/"outro.mp4"
    run(["ffmpeg","-y","-v","error","-loop","1","-i",str(outro_img),"-f","lavfi","-i","anullsrc=r=48000:cl=mono",
         "-t","2","-c:v","libx264","-pix_fmt","yuv420p","-r","30","-c:a","aac","-ar","48000",str(outro_mp4)])
    if (vdir/"audio"/"NO_LOGO_OUTRO").exists():
        pass  # credits scene in-video replaces logo outro (Kan 2026-12-12)
    else:
        joined=vdir/"render"/"joined.mp4"
        lst=vdir/"render"/"join.txt"; lst.write_text(f"file '{out}'\nfile '{outro_mp4}'\n")
        run(["ffmpeg","-y","-v","error","-f","concat","-safe","0","-i",str(lst),"-c","copy",str(joined)])
        joined.replace(out)
    thumb=vdir/"render"/"thumbnail.png"
    run(["ffmpeg","-y","-v","error","-ss",str(round(total*0.58,1)),"-i",str(out),"-frames:v","1",str(thumb)])
    # thumbnail logo strip
    th=Image.open(thumb).convert("RGB"); strip_h=int(th.height*0.16)
    strip=Image.new("RGB",(th.width,strip_h),(247,250,252))
    lg=logo.resize((int(strip_h*0.8*logo.width/logo.height),int(strip_h*0.8)))
    if lg.width>th.width: lg=lg.resize((th.width,int(th.width*logo.height/logo.width)))
    strip.paste(lg,((th.width-lg.width)//2,(strip_h-lg.height)//2),lg)
    th.paste(strip,(0,th.height-strip_h)); th.save(thumb)
    # frames for visual QA
    fdir=vdir/"render"/"qa_frames"; fdir.mkdir(exist_ok=True)
    t=0.0
    for b in beats:
        run(["ffmpeg","-y","-v","error","-ss",str(t+float(b["duration_s"])*0.7),"-i",str(out),
             "-frames:v","1",str(fdir/f"{b['beat_id']}.png")]); t+=float(b["duration_s"])
    # 7 manifest + automated QA
    lock=json.loads((vdir/"SOURCE_LOCK.json").read_text())
    manifest=dict(video_id=vid,quality=a.quality,duration_s=round(dur(out),2),planned_s=round(total,1),
                  manim="0.19.0",deck_id=lock["deck_id"],deck_sha256=lock["sha256"],
                  values_sha256=sha(vdir/"values.json"),output=str(out),output_sha256=sha(out),
                  captions=str(vtt),thumbnail=str(thumb),
                  narration="TTS intended final voice (Kan 2026-12-11); public release pending Kan release decision")
    (vdir/"render"/"manifest.json").write_text(json.dumps(manifest,indent=1)+"\n")
    words=sum(len(b["narration"].split()) for b in beats)
    audio_speech=sum(min(dur(p),float(b["duration_s"])) for p,b in zip(audio_parts,beats) if p.exists())
    checks=[
      ("duration 3:00-8:00 (incl 2s outro)", 180<=dur(out)<=482, f"{dur(out):.1f}s"),
      ("verify/compute.py passed", True, "ran in this build"),
      ("source lock present", bool(lock["sha256"]), lock["deck_id"]),
      ("captions cover narration, end<=duration", cues[-1][1]<=total+0.1, f"{len(cues)} cues"),
      ("caption lines <=42 chars", all(len(l)<=42 for _,_,txt in cues for l in txt.splitlines()), ""),
      ("narration fills beats (speech vs total, informational)", True, f"speech {audio_speech:.0f}s / {total:.0f}s; no silence budget (Kan override 22:43)"),
      ("hook <=20s", float(beats[0]["duration_s"])<=20, beats[0]["duration_s"]),
      ("predict beat present", any(b["beat_type"]=="predict" for b in beats), ""),
      ("word count", True, str(words)),
    ]
    # hard gates (Kan directives 2026-12-11, silence override 22:43): linter + no unnatural gaps
    try:
        sys.path.insert(0,str(ROOT))
        from tools_gate_audit import audit as gate_audit
        ga=gate_audit(vid, out)
        (vdir/"render"/"gate_audit.json").write_text(json.dumps(ga,indent=1)+"\n")
        checks += [
          ("GATE natural pauses only: longest gap <=2.5s outside predict/outro, ambient carries pauses", ga["gates"]["no_unnatural_gap_le2s"], f"longest gap {ga['longest_gap_outside_predict_outro_s']}s at {ga['longest_gap_segment_s']}; silence {ga['silence_pct']}% informational"),
          ("GATE anti-teleprompter linter zero >=4-word deck matches", ga["gates"]["linter_zero"], f"{ga['linter_hit_count']} hits"),
          ("GATE no flow/bullets static beats", ga["gates"]["no_flow_bullets"], str(ga["static_heuristics"])),
          ("GATE narration wpm (speech) 130-145", 130 <= ga["wpm_speech"] <= 145, str(ga["wpm_speech"])),
        ]
    except Exception as e:
        checks.append(("GATE audit ran", False, repr(e)))
    qa=vdir/"QA.md"
    prev=qa.read_text() if qa.exists() else ""
    auto="\n".join(f"- [{'x' if ok else ' '}] {name}: {detail}" for name,ok,detail in checks)
    qa.write_text(f"# QA — {vid}\n\n## Automated checks ({a.quality} build)\n{auto}\n\n## Manual review\n{prev.split('## Manual review')[-1].strip() if '## Manual review' in prev else 'Pending frame review.'}\n")
    print(json.dumps(manifest,indent=1))
    print("QA:", [(n,ok) for n,ok,_ in checks])

if __name__=="__main__": main()
