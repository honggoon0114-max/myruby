"""ffmpeg로 세로 1080x1920, 20~30초 영상을 렌더링한다.

관련 소재가 없으면 억지 자료 대신 직접 만든 그래픽·자막 화면을 쓴다.
"""
import subprocess
from pathlib import Path

FONT = "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"

def render(scenes: list[tuple[str, float]], out: Path) -> Path:
    """scenes: (자막, 초) 목록. 배경 그래픽 위에 큰 자막을 얹는다."""
    out.parent.mkdir(parents=True, exist_ok=True)
    inputs, filters = [], []
    for i, (text, dur) in enumerate(scenes):
        inputs += ["-f", "lavfi", "-t", str(dur), "-i",
                   "gradients=s=1080x1920:c0=0x12355B:c1=0x1B7F79:speed=0.02"]
        esc = text.replace("\\", "\\\\").replace(":", "\\:").replace("'", "\\'")
        filters.append(
            f"[{i}:v]drawtext=fontfile={FONT}:text='{esc}':fontsize=64:fontcolor=white:"
            f"x=(w-text_w)/2:y=(h-text_h)/2:box=1:boxcolor=black@0.45:boxborderw=28[v{i}]")
    concat = "".join(f"[v{i}]" for i in range(len(scenes))) + f"concat=n={len(scenes)}:v=1:a=0[out]"
    cmd = ["ffmpeg", "-y", *inputs, "-filter_complex", ";".join(filters + [concat]),
           "-map", "[out]", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-r", "30", str(out)]
    subprocess.run(cmd, check=True, capture_output=True)
    return out

if __name__ == "__main__":
    scenes = [
        ("성남 남한산성입구역\n한신더휴 아르크엘 청약", 4),
        ("공급 140세대\n전용 59~104㎡", 5),
        ("84타입 최고 분양가\n14억 380만 원", 5),
        ("특별공급 12월 21일\n1순위 22~23일 · 2순위 24일", 6),
        ("당첨자 발표 12월 31일\n자격은 청약홈 공고 확인", 5),
    ]
    result = render(scenes, Path("output/hansin-thehue.mp4"))
    print(result)
