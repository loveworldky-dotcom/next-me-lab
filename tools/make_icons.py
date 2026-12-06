"""넥스트미 랩 앱 아이콘 생성 (실험노트 스타일).

512 · 192 px PNG를 만듭니다. 외부 폰트 없이 도형만 사용합니다.
실행: python3 tools/make_icons.py
"""
from pathlib import Path

from PIL import Image, ImageDraw

OUT = Path(__file__).resolve().parent.parent
S = 4                      # 슈퍼샘플 배율
W = 512 * S

BG = (244, 240, 230, 255)      # #F4F0E6
PAPER = (255, 252, 243, 255)   # #FFFCF3
INK = (30, 29, 25, 255)        # #1E1D19
EDGE = (214, 203, 182, 255)    # #D6CBB6
RULE = (228, 219, 200, 255)    # #E4DBC8
GREEN = (44, 91, 73, 255)      # #2C5B49
RED = (162, 72, 47, 255)       # #A2482F


def sc(*vals):
    return tuple(int(v * S) for v in vals)


def main():
    img = Image.new("RGBA", (W, W), BG)
    d = ImageDraw.Draw(img)

    # 노트 본체
    x0, y0, x1, y1 = 128, 112, 384, 400
    d.rounded_rectangle(sc(x0, y0, x1, y1), radius=26 * S, fill=PAPER, outline=EDGE, width=5 * S)

    # 왼쪽 제본(스파인)
    d.rounded_rectangle(sc(x0, y0, x0 + 30, y1), radius=26 * S, fill=GREEN)
    d.rectangle(sc(x0 + 16, y0, x0 + 30, y1), fill=GREEN)
    for cy in (160, 216, 272, 328):
        d.ellipse(sc(x0 + 15 - 4, cy - 4, x0 + 15 + 4, cy + 4), fill=(244, 240, 230, 235))

    # 책갈피 리본
    d.rectangle(sc(336, y0, 364, y0 + 62), fill=RED)
    d.polygon([sc(336, y0 + 62), sc(350, y0 + 46), sc(364, y0 + 62)], fill=PAPER)

    # 괘선
    for ly in (160, 198, 236):
        d.line(sc(180, ly, 352, ly), fill=RULE, width=4 * S)

    # 오르는 궤적 (앱의 체중 그래프 모양)
    pts = [(182, 336), (222, 316), (262, 324), (302, 288), (346, 258)]
    d.line([sc(*p) for p in pts], fill=GREEN, width=9 * S, joint="curve")
    for i, (px, py) in enumerate(pts):
        r = 10 if i == len(pts) - 1 else 8
        d.ellipse(sc(px - r, py - r, px + r, py + r), fill=PAPER, outline=GREEN, width=6 * S)
    d.ellipse(sc(346 - 5, 258 - 5, 346 + 5, 258 + 5), fill=GREEN)

    for size in (512, 192):
        out = OUT / f"icon-{size}.png"
        img.resize((size, size), Image.LANCZOS).save(out, "PNG", optimize=True)
        print("wrote", out)


if __name__ == "__main__":
    main()
