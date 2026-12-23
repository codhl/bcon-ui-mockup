# B-CON 화면 목업 (디자인 확인용). 디자인 바꾸기, 폐쇄망 모드 스위치, 보안 색만 실제로 동작한다.
# 실행: python -m streamlit run ui_mockup/app.py --browser.gatherUsageStats false
# 물품, 수량, 규정, 문서는 모두 가상 예시다.
from base64 import b64encode
from pathlib import Path

import streamlit as st

# 로고: 그림 옆에 B-CON 글자가 붙는다. 모두 127x38 자리라서 바꿔도 위치와 크기가 그대로다.
LOGOS = {"등대": "logo.svg", "콘": "logo_cone.svg", "비콘 신호탑": "logo_beacon.svg",
         "원형 비콘": "logo_puck.svg", "네모 비콘": "logo_box.svg", "경광등": "logo_siren.svg"}


def chosen(kind: str, options: dict) -> str:
    v = st.query_params.get(kind, "")
    return v if v in options else next(iter(options))


def logo_css(name: str, color: str) -> str:
    svg = Path(__file__).with_name(LOGOS[name]).read_text(encoding="utf-8").strip().replace("currentColor", color)
    return f'background-image:url("data:image/svg+xml;base64,{b64encode(svg.encode()).decode()}")'


def brand(pic: str) -> str:
    return f'<span class="brand"><span class="{pic}"></span>B-CON</span>'


logo = chosen("logo", LOGOS)
st.set_page_config(page_title="B-CON 목업", page_icon=str(Path(__file__).with_name(LOGOS[logo])),
                   layout="wide", initial_sidebar_state="collapsed")

# ── 테마 ─────────────────────────────────────────────────────────
# 테마마다 일반(open) · 폐쇄망(closed) 색이 한 벌씩 있다. 새 테마는 여기에 한 줄만 더하면 된다.
# field 배경 / fg 배경 위 글자 / s1 뒤쪽 탭 / s2 옅은 장식 / accent 버튼 / dark 버튼 hover·글자 / soft 옅은 강조 / panel 상자 / line 선
KEYS = ["field", "fg", "s1", "s2", "accent", "dark", "soft", "panel", "line"]
PORTAL_COLORS = {"open": "#e4f0ff #0d2b57 #a9ccf7 #c9e0fb #1e63d6 #174fae #dceaff #f3f8ff #d3e2f6",
                 "closed": "#1b0a0e #ffffff #6b2029 #3a1219 #d92d32 #ff9a9c #4a161d #2a1016 #54232b"}
THEMES = {
    # 대화형 = AI 채팅(CHAT), 웹사이트형v2 = 대화형으로 바꾸기 전 포털(WEB). 색은 같고 배치만 다르다.
    "대화형": PORTAL_COLORS,
    # 입체형 = 대화형 배치에 떠 있는 판과 오목한 입력창을 쓴 것(NEO)
    "입체형": {"open": "#e9f1fb #0d2b57 #a9ccf7 #c9e0fb #1e63d6 #174fae #d7e5f8 #e9f1fb #cbdcf2",
              "closed": "#2a1116 #ffffff #6b2029 #3a1219 #d92d32 #ff9a9c #4a161d #2a1116 #54232b"},
    "웹사이트형v2": PORTAL_COLORS,
    # 테마 기능을 넣기 전 디자인. 색은 훈수안이조 대시보드 파랑과 대비색 빨강이고, 모양은 아래 CLASSIC에서 되돌린다.
    "웹사이트형v1": {"open": "#003899 #ffffff #1450b8 #0a45a8 #2b6ef6 #1c55cc #dbe6fb #eef3fb #dde5f2",
             "closed": "#9b1116 #ffffff #b3262b #a71a20 #d92d20 #b42318 #fbdcd9 #fdf1f0 #f0dedc"},
}
CHATS = ["대화형", "입체형"]  # 왼쪽 대화 목록 + 가운데 대화창을 쓰는 테마

# 대화형·입체형·웹사이트형v2의 폐쇄망 색: 빨강(기본)은 위 closed 값, 녹색은 아래 값과 GREEN 치환표를 쓴다.
COLORS = {"빨강": "", "녹색": "#07170f #ffffff #1f5c3c #10301f #1a7f48 #7fe0a8 #12402a #0d2418 #1f4a33"}
GREEN = {"#5a1821": "#125033", "#2c0f15": "#0b2a1a", "#12060a": "#030d08", "#b3222a": "#14683a", "#e6c6c8": "#c3dccd",
         "#ff9a9c": "#7fe0a8", "#d92d32": "#1f9254", "#a81e26": "#156b3c",
         "#2a1116": "#0d2618", "#421d24": "#173c27", "#14070a": "#05130b"}

# 폐쇄망 모양: 방패(처음 디자인), 대각선(12_NLP 롤 승률 예측 앱의 T1 화면을 본뜬 24도 사선)
SHAPES = ["방패", "대각선"]
SLASH_COLORS = {"빨강": "#0b0b0d #ffffff #5e1020 #2a0c13 #e2012d #ff8a9a #3a0d17 #17171b #33262a",
                "녹색": "#0a0d0b #ffffff #1c5a3a #10301f #16804a #7fe0a8 #12402a #141a16 #26352c"}

# 화면은 ?page=, 테마는 ?theme= 로 주소에 남긴다. 새로고침하거나 주소를 보내도 그대로 보인다.
MODES = {
    "open": {"home": "홈", "answer": "물품 답변"},
    "closed": {"secure": "홈", "blocked": "기밀문서 차단"},
}


def mode_of(page: str) -> str:
    return "closed" if page in MODES["closed"] else "open"


def on_mode() -> None:
    st.query_params["page"] = "secure" if st.session_state.closed else "home"


def set_logo(name: str) -> None:
    st.query_params["logo"] = name


def on_pick(kind: str, now: str) -> None:
    if st.session_state[kind] is None:  # 고른 것을 다시 누르면 선택이 풀리므로 되돌린다
        st.session_state[kind] = now
    st.query_params[kind] = st.session_state[kind]


page = st.query_params.get("page", "home")
if page not in MODES["open"] | MODES["closed"]:
    page = "home"
theme, mode = chosen("theme", THEMES), mode_of(page)
color = chosen("color", COLORS)
shape = chosen("shape", dict.fromkeys(SHAPES))
st.session_state.closed, st.session_state.color, st.session_state.shape = mode == "closed", color, shape
st.session_state.theme = theme
secure_new = mode == "closed" and theme != "웹사이트형v1"  # 색과 모양 선택은 "웹사이트형v1"을 뺀 테마의 폐쇄망 모드에서만


def tint(text: str) -> str:
    if color == "녹색":
        for red, green in GREEN.items():
            text = text.replace(red, green)
    return text



CSS = """
/* Streamlit 기본 틀 지우기 */
[data-testid="stHeader"],[data-testid="stToolbar"],[data-testid="stDecoration"]{display:none}
[data-testid="stApp"],[data-testid="stMain"]{background:#fff}
[data-testid="stMainBlockContainer"]{position:relative;padding:0;max-width:none}
[data-testid="stMainBlockContainer"]>[data-testid="stVerticalBlock"]{gap:0}
/* 글꼴은 PC에 설치된 것만 쓴다(폐쇄망) */
.bc,.st-key-top,.st-key-top *{font-family:Pretendard,'Noto Sans KR','Malgun Gothic',sans-serif!important}
.bc{color:var(--text);font-size:16px;line-height:1.6;--text:#1d2838;--muted:#5a6575}
.bc *{box-sizing:border-box;font-family:inherit!important;word-break:keep-all!important;overflow-wrap:break-word!important}
.bc h1,.bc h2,.bc h3,.bc p,.bc ol{margin:0;padding:0;color:inherit;letter-spacing:-.02em}
.bc h1{font-size:clamp(30px,4.4vw,50px);line-height:1.28;font-weight:700}
.bc h2{font-size:20px;line-height:1.4;font-weight:700}.bc h3{font-size:17px;font-weight:700}
.bc a{text-decoration:none;color:inherit}
.bc a:focus-visible,.bc input:focus-visible{outline:3px solid #f5b301;outline-offset:2px}
.wrap{max-width:1200px;margin:0 auto;padding:0 32px}
.bc .muted{color:var(--muted)}

/* ── 위쪽 줄: 로고, 메뉴, 테마, 모드 스위치 ── */
.st-key-top{box-sizing:border-box;width:100%!important;position:absolute;top:0;left:0;right:0;z-index:5;max-width:1200px;margin:0 auto;padding:18px 32px;
  display:flex;flex-direction:row;flex-wrap:wrap;align-items:center;gap:8px 20px}
.st-key-top>div{width:auto!important;flex:none}.st-key-top>div:nth-child(3){flex:1 1 200px}
.st-key-top [data-testid="stMarkdownContainer"]{margin:0!important}
.nav{display:flex;flex-wrap:wrap;align-items:center;gap:0 26px;color:var(--fg);font-size:16px}
/* 로고 자리: 어떤 로고든 127x38 */
.brand{flex:none;display:flex;align-items:center;gap:10px;width:127px;height:38px;color:var(--fg);font-size:22px;font-weight:800;letter-spacing:.01em;white-space:nowrap}
.pic{flex:none;display:block;width:36px;height:38px;background:center/contain no-repeat}
.st-key-top .nav a{color:var(--fg);text-decoration:none;padding:8px 0 5px;border-bottom:2px solid transparent}
.st-key-top .nav a.on{font-weight:700;border-color:var(--fg)}
.st-key-top p{margin:0!important}
/* 로고 옆 디자인 바꾸기: 작은 창에 모든 로고가 보인다 */
.st-key-top [data-testid="stIconMaterial"]{font-family:"Material Symbols Rounded"!important}
.st-key-top [data-testid="stPopover"] button{min-height:34px;padding:3px 10px 3px 14px;border:1.5px solid var(--fg);border-radius:17px;background:none}
.st-key-top [data-testid="stPopover"] button *{color:var(--fg)!important;font-size:14px}
[data-testid="stPopoverBody"]{width:min(500px,94vw)!important;max-width:none!important;min-width:0!important;padding:18px!important;background:#fff!important;border:0!important;border-radius:16px!important;box-shadow:0 14px 40px rgba(0,0,0,.28)!important}
[data-testid="stPopoverBody"] *{font-family:Pretendard,'Noto Sans KR','Malgun Gothic',sans-serif}
.st-key-logos{display:grid!important;grid-template-columns:repeat(auto-fit,minmax(138px,1fr));gap:10px}
.st-key-logos>div{position:relative;width:auto!important}
.st-key-logos .tile{display:flex;justify-content:center;height:100px;padding-top:16px;box-sizing:border-box;border-radius:12px;background:#eef4fd}
.st-key-logos .tile.on{box-shadow:inset 0 0 0 2.5px #1e63d6}
.st-key-logos .tile .brand{color:#0d2b57}
.st-key-logos [data-testid="stMarkdownContainer"]{margin:0!important}
.st-key-logos [data-testid="stElementContainer"]:has(button){position:absolute!important;inset:0;width:100%!important}
.st-key-logos [data-testid="stButton"],.st-key-logos button{width:100%!important;height:100px!important}
.st-key-logos button{display:flex;align-items:flex-end;padding:0 0 8px;border:0!important;border-radius:12px;background:none!important}
.st-key-logos button:hover{box-shadow:inset 0 0 0 1.5px #8db4ee}
.st-key-logos button p{font-size:14px;color:#0d2b57!important}
.st-key-logos button:focus-visible{outline:3px solid #f5b301}
.st-key-shape label p,.st-key-color label p,.st-key-theme label p{color:#0d2b57!important;font-weight:700}
.st-key-shape button,.st-key-color button,.st-key-theme button{background:#fff!important;border-color:var(--accent)!important}.st-key-shape button *,.st-key-color button *,.st-key-theme button *{color:#1d2838!important}
.st-key-shape button[aria-checked="true"],.st-key-color button[aria-checked="true"],.st-key-theme button[aria-checked="true"]{background:var(--accent)!important}.st-key-shape button[aria-checked="true"] *,.st-key-color button[aria-checked="true"] *,.st-key-theme button[aria-checked="true"] *{color:#fff!important}
/* 폐쇄망 색: 단추 앞에 색 점 */
.st-key-color button::before{content:"";flex:none;width:13px;height:13px;margin-right:7px;border-radius:50%;background:#e5383f;box-shadow:0 0 0 1.5px #fff}
.st-key-color button:nth-of-type(2)::before{background:#2fae69}
/* 폐쇄망 모드: 온오프 스위치 */
.st-key-closed label{position:relative;display:flex;align-items:center;gap:0;min-height:44px;padding:0 90px 0 0!important;cursor:pointer}
.st-key-closed label>div:not(:has([data-testid="stMarkdownContainer"])){position:absolute!important;opacity:0;pointer-events:none}
.st-key-closed label p{color:var(--fg)!important;font-size:15px;font-weight:600}
.st-key-closed label::before{content:"OFF";position:absolute;right:0;top:4px;width:78px;height:36px;border-radius:18px;background:#fff;color:var(--dark);box-shadow:0 0 0 1.5px var(--s1);
  font-size:13px;font-weight:700;line-height:36px;text-align:right;padding-right:12px;box-sizing:border-box;transition:background .35s}
.st-key-closed label::after{content:"";position:absolute;right:46px;top:8px;width:28px;height:28px;border-radius:50%;background:var(--accent);transition:right .35s cubic-bezier(.4,0,.2,1),background .35s}
.st-key-closed label:has(input:checked)::before{content:"ON";color:#fff;text-align:left;padding:0 0 0 14px;background:var(--accent);box-shadow:0 0 0 1.5px rgba(255,255,255,.75)}
.st-key-closed label:has(input:checked)::after{right:4px;background:#fff}
.st-key-closed label:has(input:focus-visible)::before{outline:3px solid #f5b301;outline-offset:2px}

/* ── 색 바탕 ── */
.field{position:relative;overflow:hidden;isolation:isolate;background:var(--field);color:var(--fg);transition:background-color .35s;border-bottom:1px solid var(--line)}

.hero{padding-top:136px;padding-bottom:64px}.hero .ask{margin:32px 0 14px}
.band{padding-top:116px;padding-bottom:40px}
.stop{display:flex;flex-wrap:wrap;gap:32px 64px;align-items:center;padding-top:124px;padding-bottom:52px}
/* 질문창 */
.ask{display:flex;align-items:center;gap:10px;background:#fff;border-radius:18px;padding:9px;box-shadow:0 0 0 1px var(--line),0 12px 32px rgba(25,50,90,.1)}
.ask input{flex:1;min-width:0;border:0;background:#fff;color:var(--text);padding:14px 16px;font-size:18px}
.ask input::placeholder{color:var(--muted);opacity:1}
.bc .go{flex:none;width:54px;height:54px;border-radius:13px;background:var(--accent);color:#fff;display:flex;align-items:center;justify-content:center;transition:background .25s}
.bc .go:hover{background:var(--dark)}
.small{box-shadow:0 0 0 1px var(--line);margin-top:36px;border-radius:14px;padding:6px}.small input{font-size:16px;padding:10px 12px}.bc .small .go{width:46px;height:46px;border-radius:10px}
/* 홈 */
.tasks{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,195px),1fr));gap:16px;padding-top:32px}
.bc .tasks a{background:var(--panel);border-radius:18px;padding:22px 20px;transition:background .2s}
.bc .tasks a:hover{background:var(--soft)}
.tasks b{display:flex;justify-content:space-between;align-items:center;font-size:18px;font-weight:700;margin-bottom:4px}.tasks span{font-size:15px}
.tasks svg,.alt svg{color:var(--accent);flex:none}
.rec{display:flex;flex-wrap:wrap;gap:2px 24px;padding:14px 0;border-bottom:1px solid var(--line)}
.rec b{flex:1 1 300px;font-weight:500}.rec i{flex:0 0 80px;font-style:normal;color:var(--dark)}.rec span{flex:0 0 100px}
/* 답변 */
.cols{display:flex;flex-wrap:wrap;gap:40px 56px;padding-top:36px}
.main{flex:999 1 520px;min-width:0}.side{flex:1 1 300px;min-width:0;align-self:flex-start;background:var(--panel);border-radius:20px;padding:26px}
.scroll{overflow-x:auto;margin-top:30px}
.bc table{width:100%;min-width:480px;border-collapse:collapse;margin:0}
.bc th,.bc td{padding:16px 0;text-align:left;border:0;border-bottom:1px solid var(--line);font-weight:400;color:inherit}
.bc thead th{font-size:14px;color:var(--muted);padding:0 0 10px}
.bar{height:12px;width:88%;background:var(--soft);border-radius:6px}.bar div{height:12px;background:var(--accent);border-radius:6px}
.bc ol{list-style:decimal;padding-left:22px;margin-top:6px}.bc li{padding:6px 0 6px 6px;margin:0;font-size:16px}
.ref{display:inline-block;min-width:26px;padding:1px 8px;border-radius:8px;background:var(--soft);color:var(--dark);font-size:14px;font-weight:700;text-align:center}
.ref.on{background:var(--accent);color:#fff}
.btns{display:flex;flex-wrap:wrap;gap:12px;margin-top:26px}
.bc .btn{min-height:52px;padding:12px 26px;border-radius:14px;border:1.5px solid var(--accent);color:var(--dark);font-weight:700}
.bc .btn.p{background:var(--accent);color:#fff}.bc .btn.p:hover{background:var(--dark)}
.src{background:#fff;border-radius:14px;padding:20px;margin-top:18px}.src h3{margin-top:10px}.src p{margin:8px 0 12px}.src mark{background:var(--soft);color:inherit}
.bc .link{color:var(--dark);font-weight:700}
/* 차단 */
.lock{flex:0 1 190px}.lock svg{display:block;width:100%}
.bc .alt{display:flex;align-items:center;gap:20px;padding:18px 0;border-bottom:1px solid var(--line)}.alt div{flex:1}.alt b{display:block;font-size:18px}
.log p{margin-top:10px}.log b{display:block}
.bc{padding-bottom:48px}
@media(max-width:600px){.wrap,.st-key-top{padding-left:18px;padding-right:18px}}
@media(prefers-reduced-motion:reduce){.field,.st-key-closed label::before,.st-key-closed label::after{transition:none}}
"""

# "웹사이트형v1" 테마의 모양: 평평한 배경, 윗선 메뉴, 작은 모서리
CLASSIC = """
.field{border-bottom:0}
.hero{padding-top:148px;padding-bottom:84px}.hero .ask{margin:30px 0 16px}
.ask{box-shadow:none;border-radius:14px;padding:10px}.bc .go{width:56px;height:56px;border-radius:10px}
.small{border:1.5px solid var(--line);border-radius:12px;padding:6px}
.tasks{gap:28px;padding-top:44px}
.bc .tasks a,.bc .tasks a:hover{background:none;border-radius:0;border-top:3px solid var(--accent);padding:18px 0 0}
.tasks b{font-size:20px;margin:0}.tasks span{font-size:16px}
.side{border-radius:16px;padding:28px}.src{border-radius:10px}.ref{border-radius:6px}.bc .btn{border-radius:10px}
.stop{padding-top:140px;padding-bottom:60px}
"""
# 기존 답변 화면은 머리글이 흰색이었다
CLASSIC_ANSWER = ":root{--field:#fff;--fg:#16233f}.band{padding-top:128px;padding-bottom:0}.cols{padding-top:32px}.st-key-top{border-bottom:1px solid var(--line);max-width:none;padding-left:max(32px,calc(50% - 568px));padding-right:max(32px,calc(50% - 568px))}"

# "대화형": 왼쪽 대화 목록 + 가운데 대화창
CHAT = """
[data-testid="stApp"],[data-testid="stMain"]{background:var(--page)}
.bc{padding:0}
.st-key-top{max-width:none;padding:18px 24px 18px 20px;gap:8px 14px}
.st-key-top>div:nth-child(3){flex:none}.st-key-top>div:nth-child(2){margin-right:auto}
.bc [data-testid="stHeaderActionElements"]{display:none}
.app{display:flex;min-height:100vh}
/* 왼쪽: 대화 목록 */
.log{flex:0 0 296px;padding:88px 14px 24px;background:var(--rail)}
.bc .log a{display:flex;align-items:center;gap:10px;padding:10px 14px;border-radius:12px;font-size:15px}
.bc .log a:hover,.bc .log a.on{background:var(--soft)}.bc .log a.on{font-weight:700}
.bc .log a.new{margin-bottom:26px;background:var(--accent);color:#fff;font-weight:700}
.log p{padding:0 14px 6px!important;font-size:14px;color:var(--muted)}
.log i{flex:none;margin-left:auto;font-style:normal;font-size:13px;font-weight:700;color:var(--stop)}
/* 가운데: 대화창 */
.chat{flex:1;min-width:0;display:flex;flex-direction:column;align-items:center;padding:96px 32px 0;overflow:clip}
.chat>div{width:100%;max-width:740px}
.start{margin:auto 0;padding-bottom:90px;text-align:center}
.art{width:150px;margin:0 auto 22px}.art svg{display:block;width:100%}
.bc .start h1{font-size:clamp(26px,3vw,36px);line-height:1.35}
.start .ask{margin:30px 0 18px;text-align:left}
.ask{background:var(--input);border-radius:28px;padding:8px;box-shadow:0 0 0 1.5px var(--edge),0 10px 30px var(--shade)}
.ask:focus-within{box-shadow:0 0 0 2px var(--accent),0 10px 30px var(--shade)}
.ask input{background:none;padding:12px 18px;font-size:17px}.bc .ask input:focus-visible{outline:none}
.bc .go{width:44px;height:44px;border-radius:50%}
.chips{display:flex;flex-wrap:wrap;gap:10px}.start .chips{justify-content:center}
.bc .chips a{display:flex;align-items:center;gap:8px;padding:9px 16px;border-radius:22px;background:var(--panel);font-size:15px;transition:background .2s}
.bc .chips a:hover{background:var(--soft)}.bc .chips a.p{background:var(--accent);color:#fff;font-weight:700}
.ico{flex:none;width:20px;height:20px;color:var(--dark)}
/* 말풍선 */
.talk{display:flex;flex-direction:column;gap:30px;padding-bottom:36px}
.me{align-self:flex-end;max-width:82%;padding:12px 20px;border-radius:22px 22px 6px 22px;background:var(--accent);color:#fff}
.ai{display:flex;gap:16px}.ai>div{flex:1;min-width:0}
.ava{flex:none;display:flex;align-items:center;justify-content:center;width:42px;height:42px;border-radius:50%;background:var(--soft)}
.ava .pic{width:32px;height:26px}
.bc .say{padding-top:7px;font-size:18px}.bc .ai p+*,.bc .ai .scroll+*,.bc .ai ol+*{margin-top:16px}
.ai .scroll{margin-top:16px}.bc td,.bc th{padding:12px 0}.bc table{min-width:420px}
.refs{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,240px),1fr));gap:10px}
.refs div{padding:14px 16px;border-radius:14px;background:var(--panel);font-size:15px}.refs b{display:block;margin-top:6px}
.ai .chips{margin-top:20px!important}.bc .tip{margin-top:16px;font-size:14px;color:var(--muted)}
/* 아래에 붙어 있는 입력창 */
.dock{position:sticky;bottom:0;margin-top:auto;padding:26px 0 22px;background:linear-gradient(transparent,var(--page) 26px)}
@media(max-width:860px){.log{display:none}.chat{padding:var(--drop) 18px 0}.ava{display:none}.start{padding-bottom:40px}}
"""
ADMIN = CHAT + """
:root{--page:#fff;--rail:#d9e9fe;--input:#fff;--edge:#b9d3f5;--shade:rgba(20,70,150,.1);--stop:#c62828;--drop:172px}
.bc{--text:#0d2b57;--muted:#3f5f8e}
.art{width:180px}
.chat{background:linear-gradient(#e4f0ff,#fff 62vh)}
.bc .chips a{background:#e6f1ff}.bc .log a:hover,.bc .log a.on{background:#fff}
"""
SHIELD = CHAT + """
:root{--page:var(--field);--rail:#12060a;--input:#12060a;--edge:var(--s1);--shade:rgba(0,0,0,.3);--stop:#ff8f92;--drop:172px}
.bc{--text:#fff;--muted:#e6c6c8}
.chat{background:radial-gradient(circle at 50% 24%,#5a1821 0,#2c0f15 24%,transparent 46%)}
.bc .go:hover{background:#b3222a}
"""
SLASH = """
:root{--rail:var(--panel);--input:var(--field)}
.chat{background:none}
/* 방패 뒤로 내려오는 굵은 사선과 가는 사선 */
.start .art{position:relative;z-index:0;width:140px;margin-bottom:48px}
.start .art::before,.start .art::after{content:"";position:absolute;z-index:-1;top:-420px;bottom:-22px;background:var(--accent);transform-origin:50% 100%;transform:skewX(-24deg);animation:slash .7s cubic-bezier(.7,0,.2,1) both}
.start .art::before{left:-14%;width:128%}.start .art::after{left:124%;width:10px;animation-delay:.1s}
@keyframes slash{from{transform:translateY(-600px) skewX(-24deg)}}
/* 입력창, 단추, 말풍선: 평행사변형 */
.ask,.ask:focus-within{gap:0;padding:2px;border-radius:0;box-shadow:none;background:var(--accent);clip-path:polygon(14px 0,100% 0,calc(100% - 14px) 100%,0 100%)}
.ask input{background:var(--field);padding:16px 22px 16px 30px;clip-path:polygon(13px 0,100% 0,calc(100% - 13px) 100%,0 100%)}
.bc .go,.bc .go:hover{width:62px;border-radius:0;background:none}
.bc .chips a,.bc .log a.new{border-radius:0;padding:10px 24px;clip-path:polygon(12px 0,100% 0,calc(100% - 12px) 100%,0 100%)}
.bc .log a{border-radius:0}.refs div{border-radius:0;border-left:3px solid var(--accent)}
.me{border-radius:0;padding:12px 30px;clip-path:polygon(14px 0,100% 0,calc(100% - 14px) 100%,0 100%)}
.ava{border-radius:0;clip-path:polygon(10px 0,100% 0,calc(100% - 10px) 100%,0 100%);width:50px}
@media(prefers-reduced-motion:reduce){.start .art::before,.start .art::after{animation:none}}
"""

# "입체형": 같은 색의 바탕에서 판이 떠오르고(--up) 입력창은 파인(--in) 모양. 뒤에서 빛이 비친다.
NEO = CHAT + """
:root{--page:var(--base);--rail:var(--base);--input:var(--base);--stop:#c62828;--drop:172px;
  --base:#e9f1fb;--hi:#fff;--lo:rgba(92,128,184,.42);--glow:#8ec5fb;--knob:linear-gradient(135deg,#2b7bf3,#5a55e0);
  --up:8px 8px 20px var(--lo),-8px -8px 20px var(--hi);--low:4px 4px 10px var(--lo),-4px -4px 10px var(--hi);
  --in:inset 4px 4px 9px var(--lo),inset -4px -4px 9px var(--hi)}
.bc{--text:#0d2b57;--muted:#3f5f8e}
.st-key-top{padding:28px 30px 18px 26px}
.st-key-top [data-testid="stPopover"] button{border:0;background:var(--base);box-shadow:var(--low)}
/* 스위치: 파인 홈 위로 점이 박힌 손잡이가 미끄러진다 */
.st-key-closed label::before,.st-key-closed label:has(input:checked)::before{background:var(--base);color:var(--fg);box-shadow:var(--in)}
.st-key-closed label::after,.st-key-closed label:has(input:checked)::after{width:32px;height:32px;top:6px;background:radial-gradient(circle,var(--accent) 0 6px,var(--base) 7px);box-shadow:2px 2px 6px var(--lo),-1px -1px 4px var(--hi)}
.st-key-closed label::after{right:44px}.st-key-closed label:has(input:checked)::after{right:2px}
/* 대화 목록 */
.log{position:relative;flex-basis:300px;margin:12px 0 12px 12px;border-radius:30px;box-shadow:var(--up);padding-top:92px}
.bc .log a:hover{background:none;box-shadow:var(--low)}.bc .log a.on{background:none;box-shadow:var(--in)}
.bc .log a,.bc .log a.new{border-radius:16px}.bc .log a.new,.bc .log a.new:hover{background:var(--knob);box-shadow:var(--low)}
/* 첫 화면: 빛, 다이얼, 떠 있는 판, 점으로 이은 카드 */
.chat{position:relative;isolation:isolate}
.bc .chat>.start{max-width:820px;position:relative;margin:auto;padding:90px 0 50px}
.start::before{content:"";position:absolute;z-index:-1;left:50%;top:-70px;width:740px;height:740px;margin-left:-370px;border-radius:50%;background:radial-gradient(circle,var(--glow) 30%,transparent 69%);opacity:.85}
.plate{padding:0 44px 40px;border-radius:36px;background:var(--base);box-shadow:18px 18px 44px var(--lo),-10px -10px 30px var(--hi)}
.dial{display:flex;align-items:center;justify-content:center;width:172px;height:172px;margin:0 auto 18px;transform:translateY(-62px);margin-bottom:-40px;border-radius:50%;background:var(--base);box-shadow:var(--up),inset 0 0 0 14px var(--base),inset 6px 6px 22px 10px var(--lo)}
.dial svg{display:block;width:100px;height:100px}
.start .ask{margin:26px 0 0}
.ask,.ask:focus-within{box-shadow:var(--in)}.ask:focus-within{outline:2px solid var(--accent)}
.bc .go,.bc .go:hover{background:var(--knob);box-shadow:2px 2px 7px var(--lo)}
.keys{position:relative;display:grid;grid-template-columns:repeat(4,1fr);gap:22px;margin-top:36px;padding-bottom:38px}
.keys::after{content:"";position:absolute;left:0;right:0;bottom:6px;height:8px;border-radius:4px;box-shadow:var(--in)}
.bc .keys a{position:relative;display:flex;flex-direction:column;align-items:center;gap:8px;padding:18px 8px 16px;border-radius:20px;background:var(--base);box-shadow:var(--up);font-weight:700;font-size:15px;transition:box-shadow .2s}
.bc .keys a:hover{box-shadow:var(--in)}
.keys .ico{width:30px;height:30px}
.keys a::after{content:"";position:absolute;z-index:1;bottom:-38px;left:50%;width:20px;height:20px;margin-left:-10px;border-radius:50%;background:radial-gradient(circle,var(--accent) 0 4px,var(--base) 5px);box-shadow:var(--low)}
/* 대화 */
.bc .chat>.dock{width:calc(100% + 56px);max-width:796px;padding-left:28px;padding-right:28px}
.me{background:var(--knob);box-shadow:var(--low)}
.bc .ai>div{padding:20px 28px 26px;border-radius:28px;background:var(--base);box-shadow:var(--up)}
.ava{background:var(--base);box-shadow:var(--low)}
.bar{background:none;box-shadow:var(--in)}.bar div{background:var(--knob)}
.refs div{background:none;border-radius:18px;box-shadow:var(--in)}
.bc .chips a{background:var(--base);box-shadow:var(--low)}.bc .chips a:hover{background:var(--base);box-shadow:var(--in)}
.bc .chips a.p,.bc .chips a.p:hover{background:var(--knob);box-shadow:var(--low)}
@media(max-width:860px){.bc .chat>.start{padding-top:70px}.plate{padding:0 20px 26px}.keys{grid-template-columns:1fr 1fr;gap:16px;padding:0}.keys::after,.keys a::after{display:none}.bc .ai>div{padding:14px 18px 22px}.start::before{top:0;width:360px;height:360px;margin-left:-180px}.bc .chat>.dock{width:100%;padding-left:0;padding-right:0}.st-key-top{padding:18px}}
"""
NEO_DARK = """
:root{--stop:#ff8f92;--drop:172px;--base:#2a1116;--hi:#421d24;--lo:#14070a;--glow:#d92d32;--knob:#d92d32}
.bc{--text:#fff;--muted:#e6c6c8}
.start::before{opacity:.55}
/* 어두운 바탕에서는 스위치 홈과 손잡이를 더 또렷하게 */
.st-key-closed label:has(input:checked)::before{background:var(--lo);box-shadow:inset 0 0 0 1.5px var(--accent)}
.st-key-closed label:has(input:checked)::after{background:radial-gradient(circle,#fff 0 5px,var(--accent) 6px)}
"""
# 입체형의 대각선: 둥근 빛 대신 판 뒤를 가르는 사선
NEO_SLASH = """
:root{--base:#17171b;--hi:#29292f;--lo:#050506;--glow:var(--accent);--knob:var(--accent)}
.start::before,.start::after{content:"";position:absolute;z-index:-1;left:50%;top:-500px;bottom:-500px;height:auto;width:230px;margin-left:-60px;border-radius:0;background:var(--accent);opacity:1;transform:skewX(-24deg)}
.start::after{width:16px;margin-left:196px}
"""

# "웹사이트형v2": 위쪽 메뉴와 카드가 있는 포털 배치
PORTAL = """
.split{display:flex;flex-wrap:wrap;align-items:center;gap:32px 48px}
.split .main{flex:999 1 460px}.art{flex:1 1 240px;max-width:330px;margin:0 auto}.art svg{display:block;width:100%}
.bc .split h1{font-size:clamp(30px,4vw,46px)}
.ico{display:block;width:44px;height:44px;color:var(--accent)}
.two{display:flex;flex-wrap:wrap;gap:40px 48px;padding-top:44px}.two>div{flex:1 1 380px;min-width:0}
.bc .two h2{margin-bottom:12px}
"""
WEB_ADMIN = PORTAL + """
.bc{--text:#0d2b57;--muted:#3f5f8e}
.field{border:0}
.hero{padding-top:112px;padding-bottom:84px}.hero .ask{margin:26px 0 16px;border:2px solid var(--accent);border-radius:14px;box-shadow:none;padding:7px}
/* 업무 바로가기: 머리띠에 걸친 흰 판 하나를 네 칸으로 나눈다 */
.tasks{position:relative;z-index:2;gap:0;padding:0;margin-top:-44px;background:#fff;border-radius:16px;box-shadow:0 10px 30px rgba(20,70,150,.14);overflow:hidden}
.bc .tasks a{background:#fff;border-radius:0;padding:26px 22px;box-shadow:1px 1px 0 var(--line)}
.bc .tasks a:hover{background:var(--panel)}.tasks b{margin-top:14px}
/* 처리 단계 */
.steps{display:flex;margin-top:22px}
.step{flex:1;position:relative;padding-top:42px;text-align:center;font-size:15px;color:var(--muted)}
.step::before{content:"";position:absolute;top:14px;left:-50%;width:100%;height:4px;background:var(--soft)}.step:first-child::before{display:none}
.step i{position:absolute;z-index:1;top:0;left:50%;margin-left:-16px;width:32px;height:32px;border-radius:50%;background:var(--soft);color:var(--dark);font-style:normal;font-weight:700;line-height:32px}
.step.ok::before,.step.now::before{background:var(--accent)}.step.ok i{background:var(--accent);color:#fff}
.step.now{color:var(--text);font-weight:700}.step.now i{background:#fff;box-shadow:inset 0 0 0 3px var(--accent)}
.two .rec b{flex-basis:200px}
"""
WEB_SHIELD = PORTAL + """
[data-testid="stApp"],[data-testid="stMain"]{background:var(--field)}
.bc{--text:#fff;--muted:#e6c6c8}
.field{border:0;background:linear-gradient(transparent 55%,var(--field)),radial-gradient(circle at 78% 46%,#5a1821 0,#2c0f15 34%,var(--field) 62%)}
.hero{padding-top:112px;padding-bottom:44px}.hero .ask{margin:26px 0 16px}
.ask{background:#12060a;box-shadow:0 0 0 1.5px var(--accent);border-radius:6px;padding:7px}.ask input{background:#12060a}
.bc .go{border-radius:3px}.bc .go:hover{background:#b3222a}
.art{max-width:320px}
.guard{display:flex;flex-wrap:wrap;gap:8px 28px;font-size:15px}.guard span{display:flex;align-items:center;gap:8px}
.guard span::before{content:"";width:9px;height:9px;background:var(--dark);transform:rotate(45deg)}
/* 모서리를 깎은 판 */
.tasks{gap:12px;padding-top:0}
.bc .tasks a{border-radius:0;padding:22px 20px;border-top:2px solid var(--accent);clip-path:polygon(0 0,100% 0,100% calc(100% - 18px),calc(100% - 18px) 100%,0 100%)}
.tasks b{margin-top:14px}.ico,.tasks svg,.alt svg{color:var(--dark)}
.rec i.no,.rec i.yes{flex:0 0 84px;text-align:center;border-radius:3px;font-size:14px;font-weight:700;line-height:28px}
.rec i.no{background:rgb(217,45,50);color:#fff}.rec i.yes{box-shadow:inset 0 0 0 1.5px var(--s1);color:#fff}
.side{border-radius:0;border-left:3px solid var(--accent)}
.stop{padding-top:112px;padding-bottom:44px}.lock{flex:0 1 280px}
"""
WEB_SLASH = """
.st-key-top{max-width:none;background:rgba(11,11,13,.94);padding-top:14px;padding-bottom:14px;padding-left:max(32px,calc(50% - 568px));padding-right:max(32px,calc(50% - 568px))}
.field{background:linear-gradient(105deg,var(--panel),var(--field) 62%);clip-path:polygon(0 0,100% 0,100% calc(100% - 44px),0 100%)}
.hero{padding-top:128px;padding-bottom:84px}.stop{padding-top:128px;padding-bottom:84px}
/* 그림 뒤를 가르는 굵은 사선과 가는 사선 */
.art,.lock{position:relative;max-width:230px}
.art::before,.lock::before,.art::after,.lock::after{content:"";position:absolute;z-index:-1;top:-420px;bottom:-420px;background:var(--accent);transform:skewX(-24deg);animation:slash .7s cubic-bezier(.7,0,.2,1) both}
.art::before,.lock::before{left:4%;width:92%}.art::after,.lock::after{left:106%;width:12px;animation-delay:.1s}
@keyframes slash{from{transform:translateX(500px) skewX(-24deg)}}
/* 질문창과 버튼: 평행사변형 */
.ask{gap:0;padding:2px;border-radius:0;box-shadow:none;background:var(--accent);clip-path:polygon(16px 0,100% 0,calc(100% - 16px) 100%,0 100%)}
.ask input{background:var(--field);padding:18px 24px 18px 30px;clip-path:polygon(15px 0,100% 0,calc(100% - 15px) 100%,0 100%)}
.bc .go,.bc .go:hover{width:66px;background:none;border-radius:0}.bc .go:hover svg{transform:translateX(4px)}
.guard span::before{width:6px;height:14px;transform:skewX(-24deg);background:var(--accent)}
/* 업무 메뉴: 맞물린 평행사변형 */
.tasks{gap:0}
.bc .tasks a{border:0;padding:24px 30px 24px 40px;margin-left:-16px;background:var(--panel);clip-path:polygon(30px 0,100% 0,calc(100% - 30px) 100%,0 100%)}
.bc .tasks a:first-child{margin-left:0;padding-left:22px;clip-path:polygon(0 0,100% 0,calc(100% - 30px) 100%,0 100%)}
.bc .tasks a:last-child{clip-path:polygon(30px 0,100% 0,100% 100%,0 100%)}
.bc .tasks a:hover{background:var(--accent)}.bc .tasks a:hover *{color:#fff}
.bc h2::before{content:"";display:inline-block;width:8px;height:18px;margin-right:12px;vertical-align:-2px;background:var(--accent);transform:skewX(-24deg)}
.rec i.no,.rec i.yes{border-radius:0;box-shadow:none;clip-path:polygon(10px 0,100% 0,calc(100% - 10px) 100%,0 100%)}.rec i.yes{background:var(--soft)}
.side{border:0;clip-path:polygon(0 0,100% 0,100% calc(100% - 30px),calc(100% - 14px) 100%,0 100%)}
@media(max-width:1000px){.bc .tasks a{padding-right:24px}}
@media(max-width:760px){.st-key-top{padding-left:18px;padding-right:18px}.art,.lock{margin:20px auto}.art::before,.lock::before,.art::after,.lock::after{top:-20px;bottom:-100px}
  .tasks{gap:8px}.bc .tasks a,.bc .tasks a:first-child,.bc .tasks a:last-child{margin:0;padding:20px 40px;clip-path:polygon(18px 0,100% 0,calc(100% - 18px) 100%,0 100%)}}
@media(prefers-reduced-motion:reduce){.art::before,.lock::before,.art::after,.lock::after{animation:none}}
"""


def icon(d: str) -> str:
    return f'<svg class="ico" viewBox="0 0 44 44" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round">{d}</svg>'


ICONS = {
    "물품 찾기": icon('<path d="M5 14l15-8 15 8v10M5 14v16l15 8V22zM20 22l15-8"/><circle cx="32" cy="31" r="6"/><path d="M36.500 35.500L41 40"/>'),
    "부족 물품 보기": icon('<path d="M6 38h32M11 38V25M20 38V17M29 38V29"/><path d="M6 11h32" stroke-dasharray="4 5"/><path d="M36 17v9M36 31v.2"/>'),
    "규정 묻기": icon('<path d="M22 11c-4-3-9-4-16-4v27c7 0 12 1 16 4 4-3 9-4 16-4V7c-7 0-12 1-16 4zM22 11v27"/><path d="M11 15c2 0 4 .3 6 1M11 22c2 0 4 .3 6 1M33 15c-2 0-4 .3-6 1"/>'),
    "청구서 쓰기": icon('<path d="M33 20V9l-5-5H8v36h13"/><path d="M14 14h12M14 21h9M14 28h5"/><path d="M25 39l1.500-6L37 22.500l4.500 4.500L31 37.500z"/>'),
    "보안 문서 찾기": icon('<path d="M22 4l15 5v12c0 9-6 15-15 19C13 36 7 30 7 21V9z"/><circle cx="21" cy="20" r="5.500"/><path d="M25 24l5 5"/>'),
    "문서 요약": icon('<path d="M9 4h19l7 7v29H9zM27 4v8h8"/><path d="M15 19h14M15 26h14M15 33h7"/>'),
    "열람 권한 확인": icon('<circle cx="14" cy="22" r="8"/><path d="M22 22h18M33 22v7M39 22v5"/><circle cx="14" cy="22" r="1.500"/>'),
    "차단 기록 보기": icon('<circle cx="22" cy="22" r="17"/><path d="M10 10l24 24"/>'),
}

# 행정: 승인 도장이 찍힌 청구서와 물품 상자
ART_ADMIN = (
    '<svg viewBox="0 0 330 290" aria-hidden="true"><rect x="96" y="14" width="184" height="236" rx="12" fill="#a9ccf7" transform="rotate(7 188 132)"/>'
    '<rect x="78" y="16" width="184" height="240" rx="12" fill="#fff"/><path d="M90 16h160a12 12 0 0 1 12 12v24H78V28a12 12 0 0 1 12-12z" fill="#1e63d6"/>'
    '<path d="M98 34h64" stroke="#fff" stroke-width="7" stroke-linecap="round"/>'
    + "".join(f'<circle cx="104" cy="{y}" r="9" fill="#dceaff"/><path d="M100 {y}l3 3.500 6-7" fill="none" stroke="#1e63d6" stroke-width="2.500" stroke-linecap="round" stroke-linejoin="round"/>'
              f'<path d="M124 {y}h{w}" stroke="#c9e0fb" stroke-width="7" stroke-linecap="round"/>' for y, w in [(80, 104), (110, 78), (140, 96)])
    + '<g transform="rotate(-12 218 196)"><circle cx="218" cy="196" r="33" fill="#fff" stroke="#1e63d6" stroke-width="4"/><circle cx="218" cy="196" r="26" fill="none" stroke="#1e63d6" stroke-width="1.500"/>'
    '<text x="218" y="204" text-anchor="middle" font-size="22" font-weight="800" fill="#1e63d6">승인</text></g>'
    '<path d="M18 196l62-24 62 24v64l-62 26-62-26z" fill="#1e63d6"/><path d="M18 196l62 24v66l-62-26z" fill="#174fae"/><path d="M18 196l62-24 62 24-62 24z" fill="#7fb0ee"/>'
    '<path d="M49 184l62 24v24l-14 6v-24l-62-25z" fill="#fff" opacity=".85"/></svg>')

# 보안: 겹겹의 방패와 자물쇠
_S = "M170 22L296 66V176C296 262 240 322 170 352C100 322 44 262 44 176V66Z"
_R = "M170 22L296 66V176C296 262 240 322 170 352Z"
ART_SHIELD = (
    '<svg viewBox="-12 -16 364 406" aria-hidden="true">'
    + "".join(f'<path d="{_S}" transform="translate(170 186) scale({k}) translate(-170 -186)" fill="none" stroke="#ff9a9c" stroke-width="1.500" opacity="{o}"/>' for k, o in [(1.2, .22), (1.1, .5)])
    + f'<path d="{_S}" fill="#d92d32"/><path d="{_R}" fill="#a81e26"/>'
    f'<path d="{_S}" transform="translate(170 186) scale(.87) translate(-170 -186)" fill="none" stroke="#fff" stroke-width="3" opacity=".9"/>'
    '<path d="M136 172v-26a34 34 0 0 1 68 0v26" fill="none" stroke="#fff" stroke-width="13"/><rect x="116" y="168" width="108" height="84" rx="12" fill="#fff"/>'
    '<circle cx="170" cy="202" r="11" fill="#a81e26"/><path d="M165 206h10l4 24h-18z" fill="#a81e26"/></svg>')

ART_SHIELD = tint(ART_SHIELD)
if shape == "대각선":  # 붉은 사선 위의 흰 방패
    ART_SHIELD = (
        f'<svg viewBox="-12 -16 364 406" aria-hidden="true"><path d="{_S}" style="fill:#fff"/><path d="{_R}" style="fill:var(--accent);opacity:.16"/>'
        '<path d="M136 172v-26a34 34 0 0 1 68 0v26" style="fill:none;stroke:var(--field);stroke-width:14"/><rect x="114" y="168" width="112" height="86" rx="4" style="fill:var(--field)"/>'
        '<path d="M172 188h20l-24 48h-20z" style="fill:var(--accent)"/></svg>')

ARROW = '<svg width="22" height="22" viewBox="0 0 22 22" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M4 11h14M12 5l6 6-6 6"/></svg>'
_body, _hole = "#ffffff", "#9b1116"
BIG_LOCK = ART_SHIELD if theme != "웹사이트형v1" else (f'<svg viewBox="0 0 220 250"><path d="M55 115V78a55 55 0 0 1 110 0v37" style="fill:none;stroke:{_body};stroke-width:20"/>'
            f'<rect x="20" y="108" width="180" height="134" rx="28" style="fill:{_body}"/>'
            f'<circle cx="110" cy="164" r="17" style="fill:{_hole}"/><path d="M102 172h16l5 36H97z" style="fill:{_hole}"/></svg>')


def link(to: str, body: str, cls: str = "") -> str:
    return f'<a class="{cls}" href="?page={to}&theme={theme}&logo={logo}&color={color}&shape={shape}" target="_self">{body}</a>'


def ask(text: str, cls: str = "", to: str = "answer") -> str:
    return f'<div class="ask {cls}"><input type="text" placeholder="{text}" aria-label="질문 입력">{link(to, ARROW, "go")}</div>'


def start(title: str, hint: str, note: str, to: str, tasks: list, recent: list) -> str:
    t = "".join(link(p, f'<b>{a}{ARROW}</b><span class="muted">{b}</span>') for a, b, p in tasks)
    if theme in CHATS:
        return chat_start(title, hint, to, tasks)
    if theme == "웹사이트형v2":
        return portal(title, hint, note, to, tasks, recent)
    r = "".join(f'<div class="rec"><b>{a}</b><i>{b}</i><span class="muted">{c}</span></div>' for a, b, c in recent)
    return (f'<div class="field"><div class="wrap hero"><h1>{title}</h1>{ask(hint, to=to)}<p>{note}</p></div></div>'
            f'<div class="wrap"><div class="tasks">{t}</div><h2 style="margin-top:36px">최근 업무</h2>{r}</div>')


def portal(title: str, hint: str, note: str, to: str, tasks: list, recent: list) -> str:
    t = "".join(link(p, f'{ICONS[a]}<b>{a}{ARROW}</b><span class="muted">{b}</span>') for a, b, p in tasks)
    if mode == "open":
        under = f'<p>{note}</p>'
        steps = "".join(f'<div class="step {c}"><i>{n}</i>{x}</div>' for n, x, c in
                        [(1, "작성", "ok"), (2, "검토 중", "now"), (3, "승인", ""), (4, "수령", "")])
        rows = "".join(f'<div class="rec"><b>{a}</b><span class="muted">{c}</span></div>' for a, _, c in recent)
        lower = (f'<div class="two"><div><h2>진행 중인 청구</h2><p>겨울 장갑 185켤레</p><div class="steps">{steps}</div></div>'
                 f'<div><h2>최근 업무</h2>{rows}</div></div>')
    else:
        under = '<div class="guard"><span>외부 연결 차단</span><span>문서별 권한 확인</span><span>접근 기록 저장</span></div>'
        rows = "".join(f'<div class="rec"><b>{a}</b><i class="{"no" if b == "차단됨" else "yes"}">{b}</i><span class="muted">{c}</span></div>' for a, b, c in recent)
        lower = f'<h2 style="margin-top:40px">접근 기록</h2>{rows}'
    return (f'<div class="field"><div class="wrap hero split"><div class="main"><h1>{title}</h1>{ask(hint, to=to)}{under}</div>'
            f'<div class="art">{ART_ADMIN if mode == "open" else ART_SHIELD}</div></div></div>'
            f'<div class="wrap"><div class="tasks">{t}</div>{lower}</div>')


def rail() -> str:
    """왼쪽 대화 목록. 첫 줄이 예시 대화(물품 답변, 기밀문서 차단)다."""
    if mode == "open":
        top, talk = "home", "answer"
        items = [("겨울 장갑 부족 수량", ""), ("소모품 처리 절차", ""), ("1창고 재고 점검표", "")]
    else:
        top, talk = "secure", "blocked"
        items = [("비공개 비축 계획 문서", "차단됨"), ("창고 출입 절차 요약", ""), ("정비 문서 열람 권한", "")]
    rows = "".join(link(talk, f'{a}{f"<i>{b}</i>" if b else ""}', "on" if i == 0 and page == talk else "") for i, (a, b) in enumerate(items))
    return f'<div class="log">{link(top, "새 대화", "new")}<p>최근 대화</p>{rows}</div>'


def chat(body: str, dock: str = "") -> str:
    return f'<div class="app">{rail()}<div class="chat">{body}{f"""<div class="dock">{dock}</div>""" if dock else ""}</div></div>'


def chat_start(title: str, hint: str, to: str, tasks: list) -> str:
    chips = "".join(link(p, f"{ICONS[a]}{a}") for a, _, p in tasks)
    if theme == "입체형":
        return chat(f'<div class="start"><div class="plate"><div class="dial">{ART_ADMIN if mode == "open" else ART_SHIELD}</div><h1>{title}</h1>'
                    f'{ask(hint, to=to)}</div><div class="keys">{chips}</div></div>')
    return chat(f'<div class="start"><div class="art">{ART_ADMIN if mode == "open" else ART_SHIELD}</div><h1>{title}</h1>'
                f'{ask(hint, to=to)}<div class="chips">{chips}</div></div>')


def talk(question: str, reply: str) -> str:
    return f'<div class="talk"><div class="me">{question}</div><div class="ai"><span class="ava"><span class="pic main-logo"></span></span><div>{reply}</div></div></div>'


def chat_answer(rows: str, places: int, total: int) -> str:
    return chat(talk("겨울 장갑이 부족한 창고와 청구 방법을 알려줘", (
        f'<p class="say">창고 {places}곳에서 모두 <b>{total}켤레</b>가 부족합니다.</p>'
        f'<div class="scroll"><table><thead><tr><th style="width:16%">창고</th><th style="width:40%">기준 대비 보유량</th><th style="width:20%">보유 / 기준</th><th>상태</th></tr></thead><tbody>{rows}</tbody></table></div>'
        '<p>청구는 이렇게 하면 됩니다.</p><ol><li>부족 수량으로 청구서를 작성합니다. <span class="ref">1</span></li>'
        '<li>담당자 확인 후 보급 담당 부서에 제출합니다. <span class="ref">2</span></li><li>받은 수량을 재고에 반영합니다. <span class="ref">2</span></li></ol>'
        '<div class="refs"><div><span class="ref">1</span><b>물품관리 내규 제12조</b>부족 수량과 청구서 작성</div>'
        '<div><span class="ref">2</span><b>물품관리 내규 제13조</b>제출과 수령 절차</div></div>'
        f'<div class="chips">{link("answer", "청구서 초안 만들기", "p")}{link("answer", "표 저장하기")}</div>'
        '<p class="tip">AI가 정리한 내용입니다. 제출 전에 원문을 확인하세요.</p>')), ask("이어서 질문하기"))


def chat_blocked() -> str:
    return chat(talk("비공개 비축 계획 문서를 보여줘", (
        '<p class="say"><b>이 문서는 보여드릴 수 없습니다.</b></p><p>열람 권한이 필요한 문서라 답변을 멈췄습니다. 문서 내용은 AI에 전달되지 않았습니다.</p>'
        '<div class="refs"><div>이유<b>열람 권한 없음</b></div><div>차단 기록<b>오늘 09:42 저장됨</b></div></div>'
        f'<div class="chips">{link("secure", "공개 규정에서 찾기", "p")}{link("secure", "열람 권한 문의")}</div>')), ask("다른 문서 질문하기", to="blocked"))


def home() -> str:
    return start(
        "군수물품 업무,<br>한 문장으로 시작하세요", "예: 겨울 장갑이 부족한 창고를 알려줘",
        "공개 자료로 답합니다. 기밀 내용은 폐쇄망 모드에서 입력하세요.", "answer",
        [("물품 찾기", "이름이나 분류로 위치 확인", "answer"), ("부족 물품 보기", "기준보다 적은 물품 확인", "answer"),
         ("규정 묻기", "관련 조항과 함께 답변 받기", "answer"), ("청구서 쓰기", "필요한 물품 초안 작성", "answer")],
        [("겨울 장갑 부족 수량과 청구 방법", "물품", "오늘 09:20"), ("사용 기한이 지난 소모품 처리 절차", "규정", "어제 16:45"),
         ("1창고 월간 재고 점검표", "문서 작성", "어제 11:10")])


def secure() -> str:
    return start(
        "보안 문서 업무,<br>이 컴퓨터 안에서만 처리합니다", "예: 열람할 수 있는 비축 관련 문서를 찾아줘",
        "외부 연결 없이 작동합니다. 권한이 없는 문서는 답변하지 않습니다.", "blocked",
        [("보안 문서 찾기", "내 권한으로 볼 수 있는 문서", "blocked"), ("문서 요약", "출처와 함께 핵심 정리", "blocked"),
         ("열람 권한 확인", "문서별 권한 상태 보기", "blocked"), ("차단 기록 보기", "막힌 요청과 이유 확인", "blocked")],
        [("비공개 비축 계획 문서 요청", "차단됨", "오늘 09:42"), ("창고 출입 절차 문서 요약", "완료", "어제 15:30"),
         ("정비 문서 열람 권한 확인", "완료", "어제 10:05")])


def answer() -> str:
    stock = [("1창고", 120, 200), ("2창고", 340, 300), ("3창고", 45, 150)]  # 이름, 보유, 기준
    short = [std - have for _, have, std in stock if std > have]
    rows = "".join(
        f'<tr><td><b>{n}</b></td><td><div class="bar"><div style="width:{min(100, round(have / std * 100))}%"></div></div></td>'
        f'<td>{have} / {std}</td><td><b>{f"{std - have}켤레 부족" if std > have else "충분"}</b></td></tr>' for n, have, std in stock)
    if theme in CHATS:
        return chat_answer(rows, len(short), sum(short))
    return (f'<div class="field"><div class="wrap band">'
            f'<p>겨울 장갑이 부족한 창고와 청구 방법을 알려줘</p>'
            f'<h1 style="font-size:clamp(28px,3.4vw,40px);margin-top:8px">창고 {len(short)}곳에서<br>모두 {sum(short)}켤레가 부족합니다</h1></div></div><div class="wrap cols"><div class="main">'
            f'<div class="scroll" style="margin-top:0"><table><thead><tr><th style="width:16%">창고</th><th style="width:42%">기준 대비 보유량</th><th style="width:20%">보유 / 기준</th><th>상태</th></tr></thead><tbody>{rows}</tbody></table></div>'
            '<h2 style="margin-top:34px">청구 방법</h2><ol><li>부족 수량을 확인하고 물품 청구서를 작성합니다. <span class="ref on">1</span></li>'
            '<li>담당자 확인을 받은 뒤 보급 담당 부서에 제출합니다. <span class="ref">2</span></li>'
            '<li>물품을 받으면 수량을 확인하고 재고에 반영합니다. <span class="ref">2</span></li></ol>'
            f'<div class="btns">{link("answer", "청구서 초안 만들기", "btn p")}{link("answer", "표 저장하기", "btn")}</div>{ask("이어서 질문하기", "small")}</div>'
            '<div class="side"><h2>답변 근거</h2><div class="src"><span class="ref on">1</span><h3>물품관리 내규 제12조</h3>'
            '<p>보유 수량이 기준보다 적은 물품은 <mark>부족 수량을 적은 청구서를 작성</mark>하여 신청한다.</p><span class="link">원문 전체 보기</span></div>'
            '<div style="padding:20px 20px 0"><span class="ref">2</span><h3 style="margin-top:10px">물품관리 내규 제13조</h3><p class="muted">제출과 수령 절차</p></div>'
            '<p class="muted" style="margin-top:22px;font-size:14px">AI가 정리한 내용입니다. 제출 전에 원문을 확인하세요.</p></div></div>')


def blocked() -> str:
    if theme in CHATS:
        return chat_blocked()
    alts = [("공개 규정에서 찾기", "누구나 볼 수 있는 물품관리 절차를 안내합니다"), ("담당 부서에 열람 문의", "문의 양식을 열어 직접 작성합니다"),
            ("질문 바꾸기", "문서 이름 대신 필요한 업무를 적어 주세요")]
    a = "".join(link("secure", f'<div><b>{t}</b><span class="muted">{d}</span></div>{ARROW}', "alt") for t, d in alts)
    return (f'<div class="field"><div class="wrap stop"><div class="main"><p>비공개 비축 계획 문서를 보여줘</p>'
            '<h1 style="margin-top:10px">이 문서는<br>보여드릴 수 없습니다</h1><p style="margin-top:18px;font-size:18px;max-width:560px">'
            '열람 권한이 필요한 문서로 분류되어 있어 답변을 멈췄습니다. 문서 내용은 AI에 전달되지 않았습니다.</p></div>'
            f'<div class="lock">{BIG_LOCK}</div></div></div><div class="wrap cols"><div class="main"><h2>대신 이렇게 할 수 있어요</h2>{a}</div>'
            '<div class="side log"><h2>차단 기록</h2><p>이유<b>열람 권한 없음</b></p><p>시각<b>오늘 09:42</b></p><p>저장 위치<b>이 컴퓨터의 보안 기록</b></p></div></div>')


VIEWS = {"home": home, "answer": answer, "secure": secure, "blocked": blocked}
palette = THEMES[theme][mode]
if secure_new:
    palette = SLASH_COLORS[color] if shape == "대각선" else COLORS[color] or palette
colors = ";".join(f"--{k}:{v}" for k, v in zip(KEYS, palette.split()))
menu = "".join(link(k, v, "on" if k == page else "") for k, v in MODES[mode].items())
if theme == "웹사이트형v1":
    extra = CLASSIC + (CLASSIC_ANSWER if page == "answer" else "")
elif theme == "웹사이트형v2":
    extra = WEB_ADMIN if mode == "open" else tint(WEB_SHIELD) + (WEB_SLASH if shape == "대각선" else "")
elif theme == "입체형":
    extra = NEO + ("" if mode == "open" else tint(NEO_DARK) + (NEO_SLASH if shape == "대각선" else ""))
else:
    extra = ADMIN if mode == "open" else tint(SHIELD) + (SLASH if shape == "대각선" else "")
if theme not in CHATS:  # 좁은 화면: 위쪽 줄이 여러 줄이 되므로 본문을 내린다
    extra += "@media(max-width:760px){.hero,.band,.stop{padding-top:184px}.art,.lock{max-width:200px}}@media(max-width:360px){.hero,.band,.stop{padding-top:232px}}"

# 로고 색: 진한 배경에서는 흰색, 밝은 배경에서는 파랑
white = secure_new or (theme == "웹사이트형v1" and page != "answer")
pics = f'.pic.main-logo{{{logo_css(logo, "#ffffff" if white else "#1e63d6")}}}'
pics += "".join(f'.pic{i}{{{logo_css(n, "#1e63d6")}}}' for i, n in enumerate(LOGOS))

with st.container(key="top"):
    st.markdown(brand("pic main-logo"), unsafe_allow_html=True)
    with st.popover("디자인 바꾸기"):
        with st.container(key="logos"):
            for i, name in enumerate(LOGOS):
                with st.container(key=f"logo{i}"):
                    st.markdown(f'<div class="tile {"on" if name == logo else ""}">{brand(f"pic pic{i}")}</div>', unsafe_allow_html=True)
                    st.button(name, key=f"pick{i}", on_click=set_logo, args=(name,))
        st.segmented_control("화면 구성", list(THEMES), key="theme", on_change=on_pick, args=("theme", theme))
        if secure_new:
            st.segmented_control("폐쇄망 색", list(COLORS), key="color", on_change=on_pick, args=("color", color))
            st.segmented_control("폐쇄망 디자인", SHAPES, key="shape", on_change=on_pick, args=("shape", shape))
    if theme not in CHATS:
        st.markdown(f'<div class="nav">{menu}</div>', unsafe_allow_html=True)
    st.toggle("폐쇄망 모드", key="closed", on_change=on_mode)

st.markdown(f'<style>:root{{{colors}}}{CSS}{extra}{pics}</style><div class="bc">{VIEWS[page]()}</div>',
            unsafe_allow_html=True)
