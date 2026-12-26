"""사진과 자막을 합성하고 FFmpeg로 장면별 MP4를 렌더링하는 Python 파이프라인."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageOps
from plans import PLANS, validate_plans
import argparse, shutil, subprocess, tempfile, os

ROOT = Path(__file__).resolve().parent
MEDIA = ROOT / "web" / "media"
W,H,FPS = 720,1280,30
PAPER,INK,CAPTION,DETAIL = "#F3EDE2","#24493E","#243C32","#605B50"

def font_path(bold=False):
    override = os.getenv("SHORTSMONG_FONT_BOLD" if bold else "SHORTSMONG_FONT")
    candidates = [override,
        f"/usr/share/fonts/opentype/noto/NotoSansCJK-{'Bold' if bold else 'Regular'}.ttc",
        f"C:/Windows/Fonts/malgun{'bd' if bold else ''}.ttf",
        "/System/Library/Fonts/AppleSDGothicNeo.ttc"]
    for path in candidates:
        if path and Path(path).is_file(): return path
    raise RuntimeError("한글 폰트 경로를 SHORTSMONG_FONT / SHORTSMONG_FONT_BOLD에 설정하세요.")

def text(draw, xy, content, size, color=INK, bold=False):
    font = ImageFont.truetype(font_path(bold),size)
    draw.text(xy,content,font=font,fill=color,anchor="lt")

def compose(scene, position, count, media):
    canvas = Image.new("RGB",(W,H),PAPER)
    with Image.open(media/scene.image) as raw:
        source = ImageOps.exif_transpose(raw).convert("RGB")
        # 원본 비율 유지: 이미지의 일부를 잘라내지 않는다.
        image = ImageOps.contain(source,(652,780),Image.Resampling.LANCZOS)
        canvas.paste(image,((W-image.width)//2,174+(780-image.height)//2))
    d=ImageDraw.Draw(canvas)
    text(d,(34,52),"ALTITUDE",50,bold=True)
    text(d,(34,111),scene.label,24)
    d.rectangle((34,144,686,146),fill=INK)
    size=39 if scene.image=="9.webp" else 46
    for idx,line in enumerate(scene.caption):
        text(d,(34,973+idx*(size+12)),line,size,CAPTION,True)
    text(d,(34,1140),scene.detail,23,DETAIL)
    d.rectangle((34,1225,686,1227),fill="#C8BFAE")
    d.rectangle((34,1225,34+int(652*position/count),1227),fill=INK)
    return canvas

def run(*args,cwd=None):
    subprocess.run(["ffmpeg","-hide_banner","-loglevel","error","-y",*map(str,args)],cwd=cwd,check=True)

def render(key, media=MEDIA, output=MEDIA):
    if not shutil.which("ffmpeg"): raise RuntimeError("FFmpeg가 PATH에 설치되어 있어야 합니다.")
    scenes=PLANS[key]; output.mkdir(parents=True,exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="shortsmong-") as tmp:
        work=Path(tmp)
        clips=[]
        for idx,scene in enumerate(scenes,1):
            frame=work/f"scene{idx}.png"
            compose(scene,idx,len(scenes),media).save(frame)
            clip=work/f"clip{idx}.mp4"
            run("-loop","1","-framerate",FPS,"-i",frame,"-frames:v",round(scene.seconds*FPS),
                "-an","-c:v","libx264","-preset","fast","-pix_fmt","yuv420p","-crf",19,"-threads",2,clip)
            clips.append(clip.name)
            if idx==1: shutil.copyfile(frame,output/f"poster-{key}.png")
        # 개별 클립을 CFR 30fps로 먼저 만든 뒤 이어 붙여 중간 사진 누락 방지
        concat=work/"concat.txt"
        concat.write_text("".join(f"file '{clip}'\n" for clip in clips),encoding="utf-8")
        silent=work/"silent.mp4"
        run("-f","concat","-safe",0,"-i",concat,"-c:v","copy",silent)
        duration=sum(s.seconds for s in scenes)
        result=output/f"{key}.mp4"
        music=ROOT/"assets"/"music.wav"
        if music.is_file():
            run("-i",silent,"-i",music,"-map","0:v:0","-map","1:a:0","-c:v","copy","-c:a","aac",
                "-af",f"volume=0.72,afade=t=in:st=0:d=0.35,afade=t=out:st={duration-1.2}:d=1.2",
                "-b:a","160k","-t",duration,"-movflags","+faststart",result)
        else:
            run("-i",silent,"-c:v","copy","-movflags","+faststart",result)
        print(f"{key}: {len(scenes)}장 / {duration:.1f}초 → {result}")
        return result

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--target",choices=["all",*PLANS],default="all")
    p.add_argument("--output",type=Path,default=MEDIA)
    args=p.parse_args();validate_plans()
    for key in PLANS if args.target=="all" else [args.target]: render(key,output=args.output.resolve())

if __name__=="__main__": main()
