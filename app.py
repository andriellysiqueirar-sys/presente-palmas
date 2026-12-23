from pathlib import Path
from datetime import datetime
from zoneinfo import ZoneInfo
import base64

import streamlit as st
from PIL import Image

# ============================================================
# CONFIGURAÇÃO
# ============================================================
st.set_page_config(
    page_title="Uma viagem, um presente",
    page_icon="",
    layout="centered",
    initial_sidebar_state="collapsed",
)

BASE_DIR = Path(__file__).parent
ASSETS = BASE_DIR / "assets"

FILES = {
    "music": ASSETS / "4 ForFun-Costa Verde.mp3",
    "gift": ASSETS / "presente_abertura.gif",
    "gift_once": ASSETS / "presente_abertura_uma_vez.gif",
    "traveler": ASSETS / "personagem_embarcando.gif",
    "flight": ASSETS / "voo_curitiba.gif",
    "boarding_pass": ASSETS / "cartao_embarque.png",
    "graciosa": ASSETS / "praia_graciosa.png",
    "ilha": ASSETS / "ilha_canela.png",
    "taquarucu": ASSETS / "taquarucu.png",
    "prata": ASSETS / "praia_do_prata.png",
}

# ============================================================
# PRESENTE: GERA GIF SEM REPETIÇÃO (TOCA UMA ÚNICA VEZ)
# ============================================================
def make_one_shot_gif(source: Path, destination: Path):
    """Cria um GIF sem extensão de repetição; assim ele toca só uma vez."""
    if not source.exists():
        return None
    try:
        if destination.exists() and destination.stat().st_mtime >= source.stat().st_mtime:
            return destination

        frames = []
        durations = []
        with Image.open(source) as im:
            try:
                while True:
                    frames.append(im.convert("RGB").copy())
                    durations.append(im.info.get("duration", 100))
                    im.seek(im.tell() + 1)
            except EOFError:
                pass

        if frames:
            # Não informar loop=0 ou loop=1: sem extensão NETSCAPE, toca uma vez.
            frames[0].save(
                destination,
                save_all=True,
                append_images=frames[1:],
                duration=durations,
                optimize=True,
                disposal=2,
            )
            return destination
    except Exception:
        return source
    return source


def local_time():
    try:
        return datetime.now(ZoneInfo("America/Sao_Paulo"))
    except Exception:
        return datetime.now()


# ============================================================
# ESTADO
# ============================================================
if "page" not in st.session_state:
    st.session_state.page = 0
if "gift_opened" not in st.session_state:
    st.session_state.gift_opened = False
if "music_started" not in st.session_state:
    st.session_state.music_started = False


def go(page: int):
    st.session_state.page = page
    st.rerun()


# ============================================================
# IDENTIDADE VISUAL — NATAL VINTAGE
# ============================================================
st.markdown(r"""
<style>
@import url('https://fonts.googleapis.com/css2?family=Great+Vibes&family=Cormorant+Garamond:wght@400;500;600;700&family=Playfair+Display:wght@500;600;700&display=swap');

:root {
    --wine: #702536;
    --wine-dark: #4e1725;
    --wine-light: #914052;
    --gold: #c49a4e;
    --gold-light: #efd18b;
    --cream: #f7efdf;
    --ink: #49352d;
}

html, body, [data-testid="stAppViewContainer"] {
    background:
      radial-gradient(ellipse at 15% 8%, rgba(255,255,255,.72), transparent 34%),
      radial-gradient(ellipse at 90% 90%, rgba(195,151,76,.12), transparent 35%),
      repeating-linear-gradient(0deg, rgba(105,72,42,.022) 0px, rgba(105,72,42,.022) 1px, transparent 1px, transparent 4px),
      #eee0c7 !important;
    color: var(--ink);
    font-family: 'Cormorant Garamond', Georgia, serif;
}
[data-testid="stHeader"] { background: transparent; }
[data-testid="stToolbar"] { right: 1rem; }
.block-container {
    max-width: 1040px;
    padding: 1.4rem 2rem 2.2rem;
}
h1, h2, h3, p, li, label {
    color: var(--ink);
    font-family: 'Cormorant Garamond', Georgia, serif;
}
.script-title {
    color: var(--wine) !important;
    font-family: 'Great Vibes', 'Segoe Script', cursive !important;
    font-size: clamp(3.2rem, 6vw, 5.1rem) !important;
    font-weight: 400 !important;
    line-height: 1.04;
    text-align: center;
    margin: .1rem 0 .45rem;
}
.eyebrow {
    color: var(--wine);
    font-family: 'Playfair Display', Georgia, serif;
    font-size: .9rem;
    font-weight: 600;
    letter-spacing: 3px;
    text-align: center;
    text-transform: uppercase;
    margin-bottom: .35rem;
}
.ornament {
    color: var(--gold);
    font-size: 1.2rem;
    letter-spacing: 9px;
    text-align: center;
    margin: .35rem 0 .85rem;
}
.lead {
    color: var(--wine);
    font-family: 'Playfair Display', Georgia, serif;
    font-size: clamp(1.35rem, 2.2vw, 1.75rem);
    font-weight: 500;
    line-height: 1.35;
    text-align: center;
    margin: .5rem auto 1.1rem;
    max-width: 820px;
}
.body-copy {
    color: var(--ink);
    font-size: clamp(1.25rem, 2vw, 1.55rem);
    line-height: 1.48;
    text-align: center;
    margin: .6rem auto 1rem;
}
.small-copy {
    color: #70594b;
    font-size: 1.12rem;
    text-align: center;
}
.art-frame {
    background: rgba(250,244,230,.7);
    border: 1.5px solid var(--gold);
    border-radius: 10px;
    box-shadow: 0 5px 16px rgba(58,32,20,.10);
    padding: 10px;
    max-width: 760px;
    margin: .7rem auto 1rem;
}
.art-frame img {
    display: block;
    width: 100%;
    height: auto;
    max-height: 480px;
    object-fit: contain;
    border-radius: 5px;
}
.gift-frame {
    max-width: 650px;
    margin: .6rem auto .8rem;
}
.gift-frame img {
    max-height: 390px;
}
.flight-frame {
    max-width: 680px;
}
.traveler-frame {
    max-width: 650px;
}
.pass-frame {
    max-width: 800px;
    margin: .8rem auto 1.1rem;
}
.pass-frame img {
    max-height: none;
}

/* Cartões de atrações */
.place-card {
    background: rgba(250,244,230,.88);
    border: 1.5px solid var(--gold);
    border-radius: 7px;
    box-shadow: 0 4px 13px rgba(58,32,20,.08);
    padding: 1rem 1rem 1.1rem;
    margin: .2rem 0 1rem;
    text-align: center;
    min-height: 100%;
}
.place-card h3 {
    color: var(--wine);
    font-family: 'Playfair Display', Georgia, serif;
    font-size: 1.45rem;
    margin: .65rem 0 .35rem;
}
.place-card p {
    color: var(--ink);
    font-size: 1.18rem;
    line-height: 1.35;
    margin: .25rem 0 0;
}
.place-image {
    display: flex;
    justify-content: center;
    align-items: center;
    width: 100%;
    margin: 0 auto;
}
.place-image img {
    display: block;
    width: min(100%, 340px);
    max-height: 225px;
    object-fit: contain;
    border: 1px solid rgba(196,154,78,.75);
    border-radius: 5px;
}

/* Carta final */
.letter {
    background: rgba(250,244,230,.93);
    border: 1.5px solid var(--gold);
    border-radius: 5px;
    box-shadow: 0 5px 18px rgba(58,32,20,.08);
    color: var(--ink);
    font-family: 'Cormorant Garamond', Georgia, serif;
    font-size: 1.3rem;
    line-height: 1.58;
    padding: 1.5rem 1.8rem;
}
.letter p { margin: 0 0 .85rem; font-size: inherit; line-height: inherit; }
.letter p:last-child { margin-bottom: 0; }
.count-box {
    background: rgba(250,244,230,.9);
    border: 1px solid var(--gold);
    border-radius: 5px;
    padding: .8rem .25rem;
    text-align: center;
}
.count-number {
    color: var(--wine);
    font-family: 'Playfair Display', Georgia, serif;
    font-size: clamp(1.4rem, 3vw, 2.2rem);
    font-weight: 700;
}
.count-label {
    color: #70594b;
    font-family: 'Playfair Display', Georgia, serif;
    font-size: .75rem;
    letter-spacing: 1px;
    text-transform: uppercase;
}

/* Botão principal em formato de placa de convite natalino.
   O botão continua sendo um controle Streamlit real e clicável. */
div[data-testid="stButton"] {
    display: flex !important;
    justify-content: center !important;
    align-items: center !important;
    width: 100% !important;
    margin: .45rem auto .65rem !important;
}
div[data-testid="stButton"] > button {
    width: min(100%, 390px) !important;
    min-height: 76px !important;
    padding: .65rem 1.2rem !important;
    margin: 0 auto !important;
    border: 3px double #d6ae63 !important;
    border-radius: 22px !important;
    background:
      linear-gradient(180deg, rgba(255,255,255,.18), transparent 28%),
      linear-gradient(180deg, #fff8e9 0%, #f4e4c5 100%) !important;
    color: var(--wine) !important;
    box-shadow: 0 4px 0 #a87b35, 0 7px 15px rgba(58,32,20,.15), inset 0 0 0 4px rgba(196,154,78,.12) !important;
    font-family: 'Great Vibes', 'Segoe Script', cursive !important;
    font-size: clamp(2rem, 3.4vw, 2.65rem) !important;
    font-weight: 500 !important;
    line-height: 1.1 !important;
    text-shadow: 0 1px 0 rgba(255,255,255,.65);
    transition: transform .15s ease, filter .15s ease;
}
div[data-testid="stButton"] > button p {
    color: var(--wine) !important;
    font-family: 'Great Vibes', 'Segoe Script', cursive !important;
    font-size: inherit !important;
    line-height: 1.1 !important;
}
div[data-testid="stButton"] > button:hover {
    border-color: #e7c77f !important;
    color: #4e1725 !important;
    filter: brightness(1.035);
    transform: translateY(-1px);
}
div[data-testid="stButton"] > button:active {
    transform: translateY(1px);
    box-shadow: 0 2px 0 #a87b35 !important;
}
div[data-testid="stButton"] > button:focus:not(:active) {
    outline: 3px solid rgba(189,150,80,.4) !important;
    outline-offset: 3px;
}

/* Ações secundárias menores e discretas */
div.st-key-back_1 button,
div.st-key-back_2 button,
div.st-key-back_3 button,
div.st-key-back_home button {
    width: min(100%, 230px) !important;
    min-height: 54px !important;
    background: linear-gradient(180deg, #8f4052 0%, #702536 100%) !important;
    color: #f6d98e !important;
    border: 2px solid #d6ae63 !important;
    border-radius: 8px !important;
    box-shadow: 0 3px 0 #4e1725 !important;
    font-size: clamp(1.65rem, 2.5vw, 2rem) !important;
}
div.st-key-back_1 button p,
div.st-key-back_2 button p,
div.st-key-back_3 button p,
div.st-key-back_home button p {
    color: #f6d98e !important;
}

hr { border-color: rgba(189,150,80,.5); }
[data-testid="stImage"] img { border-radius: 5px; }
footer { visibility: hidden; }

/* MOBILE */
@media (max-width: 700px) {
    .block-container {
        padding: .75rem .8rem 1.6rem !important;
        max-width: 100% !important;
    }
    .script-title {
        font-size: clamp(2.7rem, 10vw, 3.7rem) !important;
        line-height: 1.05;
        margin-bottom: .35rem;
    }
    .eyebrow {
        font-size: .72rem;
        letter-spacing: 1.8px;
    }
    .lead {
        font-size: 1.28rem;
        line-height: 1.32;
        margin: .45rem auto .75rem;
        padding: 0 .15rem;
    }
    .body-copy {
        font-size: 1.18rem;
        line-height: 1.4;
    }
    .art-frame {
        max-width: min(100%, 480px);
        padding: 6px;
        margin: .45rem auto .7rem;
    }
    .art-frame img {
        max-height: 290px;
        width: 100%;
        object-fit: contain;
    }
    .gift-frame { max-width: min(100%, 430px); }
    .gift-frame img { max-height: 270px; }
    .traveler-frame { max-width: min(100%, 430px); }
    .flight-frame { max-width: min(100%, 440px); }
    .pass-frame { max-width: 100%; }
    .place-card {
        padding: .75rem .7rem .9rem;
        margin: .15rem 0 .8rem;
    }
    .place-card h3 { font-size: 1.3rem; }
    .place-card p { font-size: 1.08rem; }
    .place-image img {
        width: min(100%, 300px);
        max-height: 205px;
    }
    .letter {
        padding: 1rem 1rem;
        font-size: 1.13rem;
        line-height: 1.5;
    }
    .count-box { padding: .65rem .1rem; }
    .count-number { font-size: 1.35rem; }
    .count-label { font-size: .58rem; letter-spacing: .35px; }
    div[data-testid="stButton"] > button {
        width: min(94%, 360px) !important;
        min-height: 70px !important;
        padding: .55rem .7rem !important;
        font-size: clamp(1.95rem, 7vw, 2.35rem) !important;
    }
    div.st-key-back_1 button,
    div.st-key-back_2 button,
    div.st-key-back_3 button,
    div.st-key-back_home button {
        width: min(72%, 245px) !important;
        min-height: 55px !important;
        font-size: 1.8rem !important;
    }
    [data-testid="stHorizontalBlock"] {
        gap: .55rem !important;
    }
}
@media (max-width: 420px) {
    .block-container { padding-left: .65rem !important; padding-right: .65rem !important; }
    .script-title { font-size: clamp(2.45rem, 10vw, 3.15rem) !important; }
    .art-frame img { max-height: 245px; }
    .gift-frame img { max-height: 235px; }
    div[data-testid="stButton"] > button {
        min-height: 66px !important;
        font-size: 1.95rem !important;
    }
}
</style>
""", unsafe_allow_html=True)


# ============================================================
# ELEMENTOS REUTILIZÁVEIS
# ============================================================
def title(text: str, eyebrow: str | None = None):
    if eyebrow:
        st.markdown(f'<div class="eyebrow">{eyebrow}</div>', unsafe_allow_html=True)
    st.markdown(f'<div class="script-title">{text}</div>', unsafe_allow_html=True)
    st.markdown('<div class="ornament">✧ ❦ ✧</div>', unsafe_allow_html=True)


def show_image(path: Path, frame_class: str, alt: str):
    if not path.exists():
        st.warning(f"Não encontrei o arquivo {path.name} dentro da pasta assets.")
        return False
    try:
        with Image.open(path) as im:
            width, height = im.size
        data = base64.b64encode(path.read_bytes()).decode("ascii")
        suffix = path.suffix.lower()
        mime = "image/gif" if suffix == ".gif" else "image/png"
        st.markdown(
            f'<div class="art-frame {frame_class}"><img src="data:{mime};base64,{data}" '
            f'alt="{alt}" style="aspect-ratio:{width}/{height};"></div>',
            unsafe_allow_html=True,
        )
        return True
    except Exception:
        st.image(str(path), use_container_width=True)
        return True


def start_music():
    if not st.session_state.music_started or not FILES["music"].exists():
        return
    encoded = base64.b64encode(FILES["music"].read_bytes()).decode("ascii")
    st.markdown(
        f'<audio autoplay loop><source src="data:audio/mpeg;base64,{encoded}" type="audio/mpeg"></audio>',
        unsafe_allow_html=True,
    )


def primary_button(label: str, key: str, target: int):
    if st.button(label, key=key, use_container_width=False):
        go(target)


def secondary_button(label: str, key: str, target: int):
    if st.button(label, key=key, use_container_width=False):
        go(target)


# A música permanece nas telas seguintes após o clique inicial.
start_music()


# ============================================================
# TELA 1 — PRESENTE
# ============================================================
if st.session_state.page == 0:
    title("Feliz Natal, meu amor", "Dezembro • Uma surpresa especial")
    st.markdown('<div class="lead">Preparei uma coisa diferente para você...</div>', unsafe_allow_html=True)

    if not st.session_state.gift_opened:
        if FILES["gift"].exists():
            try:
                with Image.open(FILES["gift"]) as gif:
                    gif.seek(0)
                    first_frame = gif.convert("RGB").copy()
                from io import BytesIO
                buffer = BytesIO()
                first_frame.save(buffer, format="PNG")
                encoded_frame = base64.b64encode(buffer.getvalue()).decode("ascii")
                st.markdown(
                    f'<div class="art-frame gift-frame"><img src="data:image/png;base64,{encoded_frame}" '
                    f'alt="Presente de Natal" style="aspect-ratio:{first_frame.width}/{first_frame.height};"></div>',
                    unsafe_allow_html=True,
                )
            except Exception:
                show_image(FILES["gift"], "gift-frame", "Presente de Natal")
        else:
            st.markdown('<div class="lead">Um presente espera por você</div>', unsafe_allow_html=True)

        st.markdown('<div class="body-copy">Tem algo especial esperando para ser descoberto.</div>', unsafe_allow_html=True)
        if st.button("Abra seu Presente", key="open_gift"):
            st.session_state.gift_opened = True
            st.session_state.music_started = True
            st.rerun()
    else:
        one_shot = make_one_shot_gif(FILES["gift"], FILES["gift_once"])
        if one_shot and one_shot.exists():
            show_image(one_shot, "gift-frame", "Presente se abrindo")
        st.markdown('<div class="body-copy">E essa é só a primeira parte da surpresa...</div>', unsafe_allow_html=True)
        if st.button("Continuar", key="continue_gift"):
            go(1)


# ============================================================
# TELA 2 — EMBARQUE
# ============================================================
elif st.session_state.page == 1:
    title("Seu embarque vai começar")
    st.markdown(
        '<div class="lead">Passageiro, prepare-se para uma experiência especial.</div>',
        unsafe_allow_html=True,
    )
    show_image(FILES["traveler"], "traveler-frame", "Viajante caminhando para o avião")
    st.markdown(
        '<div class="body-copy">Destino: uma viagem feita para criar lembranças.</div>',
        unsafe_allow_html=True,
    )
    primary_button("Embarcar", "board_now", 2)
    secondary_button("Voltar", "back_1", 0)


# ============================================================
# TELA 3 — VOO E CARTÃO DE EMBARQUE
# ============================================================
elif st.session_state.page == 2:
    title("Próxima parada: Palmas")
    st.markdown(
        '<div class="lead">Nossa viagem está marcada. Agora é hora de decolar.</div>',
        unsafe_allow_html=True,
    )
    show_image(FILES["flight"], "flight-frame", "Avião voando em direção a Palmas")
    st.markdown('<div class="ornament">C W B　 ✧　 P M W</div>', unsafe_allow_html=True)
    show_image(FILES["boarding_pass"], "pass-frame", "Cartão de embarque Curitiba para Palmas")
    primary_button("Conhecer nossos passeios", "see_places", 3)
    secondary_button("Voltar", "back_2", 1)


# ============================================================
# TELA 4 — DIÁRIO DE PASSEIOS
# ============================================================
elif st.session_state.page == 3:
    title("Nosso diário de viagem")
    st.markdown(
        '<div class="lead">Quatro lugares para conhecer e muitas lembranças para guardar.</div>',
        unsafe_allow_html=True,
    )

    places = [
        ("Praia da Graciosa", "Um passeio à beira do lago, para aproveitar a paisagem e o momento.", "graciosa"),
        ("Ilha Canela", "Um refúgio cercado pelas águas do lago, perfeito para um dia diferente.", "ilha"),
        ("Taquaruçu", "Natureza, cachoeiras e cenários para explorar sem pressa.", "taquarucu"),
        ("Praia do Prata", "Um cantinho para descansar, curtir a água e aproveitar o dia.", "prata"),
    ]

    left, right = st.columns(2, gap="medium")
    for index, (name, description, key) in enumerate(places):
        column = left if index % 2 == 0 else right
        with column:
            image_path = FILES[key]
            if image_path.exists():
                try:
                    data = base64.b64encode(image_path.read_bytes()).decode("ascii")
                    st.markdown(
                        f'<div class="place-card"><div class="place-image">'
                        f'<img src="data:image/png;base64,{data}" alt="{name}"></div>'
                        f'<h3>{name}</h3><p>{description}</p></div>',
                        unsafe_allow_html=True,
                    )
                except Exception:
                    st.markdown(f'<div class="place-card"><h3>{name}</h3><p>{description}</p></div>', unsafe_allow_html=True)
                    st.image(str(image_path), use_container_width=True)
            else:
                st.error(f"Imagem não encontrada: {image_path.name}")
                st.markdown(
                    f'<div class="place-card"><h3>{name}</h3><p>{description}</p></div>',
                    unsafe_allow_html=True,
                )

    primary_button("Chegar à nossa última parada", "to_final", 4)
    secondary_button("Voltar", "back_3", 2)


# ============================================================
# TELA 5 — CARTA, CONTAGEM REGRESSIVA E CLIMA
# ============================================================
elif st.session_state.page == 4:
    title("O melhor destino é estar com você")

    letter = """
    <div class="letter">
      <p>Amor,</p>
      <p>Este ano não foi fácil. Acho que nunca será, porque somos adultos agora e a vida nem sempre é simples.</p>
      <p>Mas, ao longo desses anos, sempre quis te dar presentes dos quais eu não tivesse dúvidas de que você iria gostar. Sempre fiz o que pude: um tênis aqui, uma coisinha ali...</p>
      <p>Mas, neste ano, pude te proporcionar experiências. E essa é mais uma delas.</p>
      <p>Você, que já me proporcionou tantas experiências e me abriu os olhos para o mundo além de Araucária. Você me mostrou que posso sonhar e, mais do que isso, que sou capaz de conquistar e realizar meus sonhos.</p>
      <p>Hoje, nossos presentes ainda são nacionais, mas, no ritmo em que estamos, logo vão atravessar fronteiras!</p>
      <p>Mas sabe o que é melhor do que tudo isso? É saber que, em qualquer lugar a que eu vá, vou estar sempre em casa. Porque, na mala, posso levar roupas, mas o meu lar estará sempre segurando a minha mão, e eu o chamando de Amor.</p>
      <p>Eu te amo!</p>
      <p><strong>Feliz Natal, Pinóquio!</strong></p>
    </div>
    """
    st.markdown(letter, unsafe_allow_html=True)

    st.markdown('<div class="ornament">✧ ❦ ✧</div>', unsafe_allow_html=True)
    st.markdown('<div class="lead">A contagem para nossa viagem</div>', unsafe_allow_html=True)

    @st.fragment(run_every="1s")
    def countdown():
        now = local_time()
        departure = datetime(2027, 6, 11, 0, 0, 0, tzinfo=now.tzinfo)
        remaining = max(0, int((departure - now).total_seconds()))
        values = [
            (remaining // 86400, "Dias"),
            ((remaining % 86400) // 3600, "Horas"),
            ((remaining % 3600) // 60, "Minutos"),
            (remaining % 60, "Segundos"),
        ]
        cols = st.columns(4, gap="small")
        for col, (value, label) in zip(cols, values):
            with col:
                st.markdown(
                    f'<div class="count-box"><div class="count-number">{value:02d}</div>'
                    f'<div class="count-label">{label}</div></div>',
                    unsafe_allow_html=True,
                )

    countdown()

    st.markdown('<div class="ornament">✧ ❦ ✧</div>', unsafe_allow_html=True)
    st.markdown('<div class="lead">Palmas em junho</div>', unsafe_allow_html=True)
    st.markdown(
        '<div class="body-copy">A previsão do tempo para junho de 2027 ainda não está disponível com confiabilidade. '
        'Mais perto da viagem, poderemos consultar as condições para os dias 11, 12 e 13.</div>',
        unsafe_allow_html=True,
    )
    st.markdown(
        '<div class="small-copy">Por enquanto, fica reservado o espaço para a previsão da nossa viagem.</div>',
        unsafe_allow_html=True,
    )
    secondary_button("Voltar ao início", "back_home", 0)


# ============================================================
# RODAPÉ
# ============================================================
st.markdown('<div class="ornament">✧ ❦ ✧</div>', unsafe_allow_html=True)
st.markdown('<div class="small-copy">Feito com carinho, para uma viagem a dois.</div>', unsafe_allow_html=True)
