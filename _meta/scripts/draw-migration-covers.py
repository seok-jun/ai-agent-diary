"""Typeset the series covers from the numbered editorial illustrations with Playwright."""
import argparse
from base64 import b64decode, b64encode
from html import escape
from pathlib import Path

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[2]
SERIES = "legacy-migration-harness"
ART = ROOT / "_meta/illustrations" / SERIES
# Layout, paper, ink, and deliberate headline breaks.
COVERS = [
    ("band", "#172e4b", "#fff3d8", ("같은 화면을 다섯 번 채점했더니",)),
    ("left", "#d5e344", "#202020", ("놓친 것은", "목록에 없던", "것이었다")),
    ("band", "#edd8b9", "#401f1f", ("한 번 옮긴 화면을 처음부터 다시 옮기기로 했다",)),
    ("right", "#f3e8bc", "#163d32", ("화면 코드에", "안 보이는 동작을", "찾았다")),
    ("left", "#192c44", "#fce7c5", ("98.3%였는데", "조회가", "안 됐다")),
    ("band", "#292744", "#ffdaba", ("같은 오답도 통과한다",)),
    ("right", "#502938", "#ffdda3", ("깔끔하게", "끝내려다", "하루 반을 썼다")),
    ("band", "#19375e", "#fff1c9", ("다섯 화면을 한꺼번에 돌렸다",)),
    ("left", "#ecca9f", "#332324", ("하네스가", "멈추지", "않았다")),
    ("band", "#172d2e", "#fff2d3", ("그래서 세어 봤다 (점수판)",)),
]
STYLE = """
* { box-sizing: border-box }
body { margin: 0; font-family: 'Malgun Gothic', sans-serif }
main { width: 1200px; height: 630px; display: flex; background: var(--paper); color: var(--ink) }
img { width: 63%; height: 100%; object-fit: cover; min-width: 0 }
.copy { width: 37%; padding: 40px 28px 42px; display: flex; flex-direction: column; justify-content: space-between }
.left .copy { order: -1 }
header { display: flex; justify-content: space-between; align-items: baseline; gap: 12px;
  font-size: 19px; font-weight: 700; border-top: 3px solid; padding-top: 10px }
header b { font: bold 30px Georgia, serif }
h1 { margin: 0; font-size: 57px; line-height: 1.21; letter-spacing: -.065em; font-weight: 900 }
h1 span { display: block; white-space: nowrap }
.band { flex-direction: column }
.band img { width: 100%; height: 75%; object-position: center 50% }
.band .copy { width: 100%; height: 25%; padding: 18px 36px 20px; justify-content: center }
.band header { padding: 0; margin-bottom: 6px; border: 0; line-height: 1 }
.band h1 { line-height: 1.15; font-size: 60px }
"""


def render(chrome):
    posts = sorted((ROOT / "docs/series" / SERIES).glob("0*.md"))
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(executable_path=chrome)
        page = browser.new_page(viewport={"width": 1200, "height": 630}, device_scale_factor=2)
        for number, (post, design) in enumerate(zip(posts, COVERS, strict=True), 1):
            layout, paper, ink, lines = design
            illustration = ART / f"{number:02d}.jpg"
            out = ROOT / "docs/assets/images" / SERIES / post.stem / "thumbnail.jpg"
            out.parent.mkdir(parents=True, exist_ok=True)
            image_data = b64encode(illustration.read_bytes()).decode("ascii")
            headline = "".join(f"<span>{escape(line)}</span>" for line in lines)
            page.set_content(f"""<!doctype html><html lang="ko"><meta charset="utf-8"><style>{STYLE}</style>
                <main class="{layout}" style="--paper:{paper};--ink:{ink}">
                  <img alt="" src="data:image/jpeg;base64,{image_data}"><section class="copy">
                  <header>레거시 이관 하네스 일지<b>{number:02d}</b></header>
                  <h1>{headline}</h1></section></main></html>""")
            page.evaluate("""async () => {
                await document.fonts.ready;
                await document.images[0].decode();
                const h = document.querySelector('h1');
                while (h.scrollWidth > h.clientWidth && parseFloat(getComputedStyle(h).fontSize) > 28) {
                    h.style.fontSize = (parseFloat(getComputedStyle(h).fontSize) - 1) + 'px';
                }
            }""")
            cover = page.screenshot(path=str(out), type="jpeg", quality=87)
            preview = page.evaluate("""async data => {
                const image = new Image();
                image.src = "data:image/jpeg;base64," + data;
                await image.decode();
                const canvas = document.createElement("canvas");
                canvas.width = 480;
                canvas.height = 252;
                const ctx = canvas.getContext("2d");
                ctx.imageSmoothingQuality = "high";
                ctx.drawImage(image, 0, 0, 480, 252);
                return canvas.toDataURL("image/jpeg", 0.87).split(",")[1];
            }""", b64encode(cover).decode("ascii"))
            out.with_name("preview.jpg").write_bytes(b64decode(preview))
        browser.close()


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--chrome", help="Path to a Chromium or Chrome executable")
    render(parser.parse_args().chrome)
