"""Rebuild the two 2026-12-17 diagrams at article and phone widths."""
from html import escape
from pathlib import Path

OUT = Path(__file__).resolve().parents[2] / 'docs/assets/images/standalone/2026-12-17-verifying-the-verifier'
INK, MUTED, RULE = '#172e48', '#4b6074', '#899aab'
BLUE, ORANGE, RED = '#1467b4', '#b9580c', '#bb332f'


def label(x, y, value, size=16, weight=400, color=INK, anchor='middle'):
    return (f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" '
            f'text-anchor="{anchor}" fill="{color}">{escape(value)}</text>')


def save(name, phone, height, title, desc, body):
    width = 360 if phone else 700
    suffix = '-mobile' if phone else ''
    content = '\n'.join(body)
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-labelledby="title desc">
<title id="title">{escape(title)}</title>
<desc id="desc">{escape(desc)}</desc>
<rect width="100%" height="100%" fill="white"/>
<g font-family="Malgun Gothic, Apple SD Gothic Neo, Noto Sans KR, sans-serif" stroke-linecap="round" stroke-linejoin="round">
{label(10, 29, title, 18 if phone else 21, 700, anchor='start')}
{content}
</g>
</svg>
'''
    (OUT / f'{name}{suffix}.svg').write_text(svg, encoding='utf-8', newline='\n')


def icon(x, y, drawing, scale=1):
    return (f'<g transform="translate({x} {y}) scale({scale}) translate(-60 -32)" '
            f'stroke="{RULE}" stroke-width="1.6" fill="white">{drawing}</g>')


def pointer(x, y):
    return (f'<path transform="translate({x} {y})" d="M0 0L3 19L8 14L13 22L17 20L12 12L19 11Z" '
            f'stroke="white" fill="{INK}"/>')


def arrow(x, y, length, color, down=False, stopped=False):
    line = (f'<path d="M0 0h{length}" stroke-dasharray="4 5"/>' if stopped else
            f'<path d="M0 0h{length}m-7-5 7 5-7 5"/>')
    return (f'<g transform="translate({x} {y}) rotate({90 if down else 0})" '
            f'fill="none" stroke="{color}" stroke-width="1.8">{line}</g>')


FORM = f'''<rect x="9" y="5" width="100" height="54" rx="4"/>
<path d="M9 16H109M16 11H19M23 11H26M30 11H33M19 45h25m-25 6h36"/>
<rect x="18" y="23" width="81" height="13" rx="2" stroke="{BLUE}"/>
<path d="M87 28l3 3 3-3" stroke="{BLUE}" fill="none"/>'''
TABLE = f'''<rect x="12" y="7" width="93" height="50" rx="3"/>
<path d="M12 20H105M12 32H105M12 45H105M41 7V57M76 7V57"/>
<path d="M18 14h15m15 0h20m14 0h15" stroke="{INK}"/>'''


def query(phone):
    data = [
        ('화면에서 값 선택', '선택 상자 세 개', FORM + pointer(85, 30)),
        ('값이 남지 않음', '조회 조건을 못 만듦', FORM +
         f'<g stroke="{RED}"><path d="M25 29h37" stroke-dasharray="3 4"/>'
         '<circle cx="95" cy="46" r="13"/><path d="M90 41l10 10m0-10L90 51" stroke-width="2.5"/></g>'),
        ('조회 불가', '결과를 볼 수 없음',
         '<rect x="14" y="8" width="92" height="48" rx="4" stroke-dasharray="4 4"/><path d="M49 32H71" stroke-width="2.5"/>'),
        ('DB 대조', '조건을 직접 입력',
         '<path d="M30 4h47l14 14v42H30Z M77 4v14h14"/>'
         f'<path d="M40 22h27m-27 10h39m-39 10h39m-39 9h26" stroke="{ORANGE}" stroke-width="2.4"/>'),
        ('두 쿼리 실행', '원본과 새 쿼리에 같은 조건',
         f'<g stroke="{ORANGE}"><path d="M7 16v32a23 8 0 0 0 46 0V16M67 16v32a23 8 0 0 0 46 0V16"/>'
         '<ellipse cx="30" cy="16" rx="23" ry="8"/><ellipse cx="90" cy="16" rx="23" ry="8"/>'
         '<path d="M7 32a23 8 0 0 0 46 0M67 32a23 8 0 0 0 46 0" fill="none"/></g>'),
        ('결과 일치', '같은 행이 나옴', TABLE +
         f'<g stroke="{ORANGE}"><circle cx="95" cy="46" r="13"/><path d="M88 46l5 5 9-11" stroke-width="2.5" fill="none"/></g>'),
    ]
    body = ['<path d="M10 305H350" stroke="#ced8e0"/>' if phone else
            '<path d="M10 192H690" stroke="#ced8e0"/>']
    for i, (title, note, draw) in enumerate(data):
        row, col = divmod(i, 3)
        color = RED if i == 1 else INK
        stroke = RULE if i == 1 else (ORANGE if row else BLUE)
        if phone:
            y = 82 + row * 266 + col * 89
            body.extend([icon(70, y, draw, .89), label(144, y - 4, title, 16, 700, color, 'start'),
                         label(144, y + 19, note, 14, 400, MUTED, 'start')])
            if col < 2:
                body.append(arrow(70, y + 34, 21, stroke, down=True, stopped=i == 1))
        else:
            x, y = 108 + col * 242, 86 + row * 151
            body.extend([icon(x, y, draw, 1.12), label(x, y + 62, title, 17, 700, color),
                         label(x, y + 85, note, 15, 400, MUTED)])
            if col < 2:
                body.append(arrow(x + 78, y, 86, stroke, stopped=i == 1))
    save('query-paths', phone, 570 if phone else 343, 'DB 대조는 어디서 시작했나',
         '화면에서는 고른 값이 남지 않아 조회하지 못했다. DB 대조는 조회 조건을 두 쿼리에 직접 넣어 같은 결과를 얻었다.', body)


def clicks(phone):
    mid = 180 if phone else 350
    gap = 89 if phone else 171
    body = [label(mid, 74, '좌표로 누른 곳이 빗나감', 17, 700),
            f'<path d="M{mid} 85v18m-{gap} 19v-12q0-7 7-7h{2*gap-14}q7 0 7 7v12" stroke="{RULE}" stroke-width="1.5" fill="none"/>']
    radio = (f'<circle cx="17" cy="19" r="7"/><circle cx="17" cy="19" r="3.5" fill="{BLUE}" stroke="none"/>'
             '<circle cx="17" cy="44" r="7"/><path d="M31 19h35M31 44h35" stroke-width="3"/>'
             f'<path d="M83 36l10 10m0-10L83 46" stroke="{RED}" stroke-width="2.5"/>' + pointer(91, 42))
    add = (f'<g transform="translate(0 19) scale(1 .72)">{TABLE}</g>'
           f'<g stroke="{ORANGE}"><rect x="75" y="2" width="30" height="16" rx="3"/><path d="M86 10h8m-4-4v8"/>'
           '<path d="M14 38h89" stroke-opacity=".45" stroke-width="6"/></g>'
           f'<path d="M55 5l10 10m0-10L55 15" stroke="{RED}" stroke-width="2.5"/>' + pointer(62, 13))
    for x, draw, stroke, fill, title, notes, result in [
        (mid-gap, radio, BLUE, '#e8f3ff', '라디오 버튼', ['그대로인 값을 보고', '기능이 고장 났다고 판정'], ['멀쩡한 기능을', '결함으로 기록']),
        (mid+gap, add, ORANGE, '#fff0e3', '행 추가 버튼', ['새 행인 줄 알고', '맨 위 행에 시험 값을 저장'], ['개발 DB의 기존 행을', '덮어씀']),
    ]:
        w = 168 if phone else 324
        body.extend([icon(x, 162, draw, 1 if phone else 1.16), label(x, 226, title, 16 if phone else 18, 700),
                     label(x, 253, notes[0], 14 if phone else 16, 400, MUTED),
                     label(x, 275, notes[1], 14 if phone else 16, 400, MUTED),
                     arrow(x, 288, 23, stroke, down=True),
                     f'<rect x="{x-w//2}" y="324" width="{w}" height="{68 if phone else 52}" rx="8" fill="{fill}"/>'])
        if phone:
            body.extend([label(x, 353, result[0], 15, 700), label(x, 375, result[1], 15, 700)])
        else:
            body.append(label(x, 356, ' '.join(result), 17, 700))
    save('missed-clicks', phone, 404 if phone else 388, '같은 조작 실수로 무엇이 바뀌었나',
         '라디오 버튼을 빗나가 정상 기능을 결함으로 기록했다. 행 추가 버튼을 빗나가 개발 DB의 기존 행을 덮어썼다.', body)


if __name__ == '__main__':
    for mobile in (False, True):
        query(mobile)
        clicks(mobile)
