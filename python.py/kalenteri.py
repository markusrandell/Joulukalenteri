import streamlit as st
st.title("Hyvää joulukuuta rakas Pumpuli❤️")
from datetime import datetime

st.set_page_config(
    page_title="Joulukalenteri ❤️",
    page_icon="🎄",
    layout="centered"
)

# Päivän numero (1-24)
today = min(datetime.now().day, 24)

# Session State
if "opened" not in st.session_state:
    st.session_state.opened = None

if "opened_days" not in st.session_state:
    st.session_state.opened_days = []

# Tyylit
st.markdown("""
<style>
.stApp {
    background: linear-gradient(
        135deg,
        #102b24,
        #174b38,
        #102b24
    );
    color: white;
}

h1, h2, h3 {
    text-align: center;
}

.door {
    background: #9e2635;
    padding: 25px;
    border-radius: 18px;
    text-align: center;
    border: 3px solid #e5bd73;
    box-shadow: 0 0 20px rgba(0,0,0,0.3);
}

.main-title {
    color: #f5d58b;
}

.footer {
    color: #f5d58b;
    text-align: center;
    margin-top: 20px;
}
</style>
""", unsafe_allow_html=True)


# Yllätykset
surprises = {
    1: {"image": "luukku1.jpg", "text": "❤️Flunssas❤️"},
    2: {"image": "luukku2.jpg", "text": "❤️pusuttelee Laajasalos❤️"},
    3: {"image": "luukku3.jpg", "text": "❤️Saavuin Vaasaan ekaa kertaa❤️"},
    4: {"image": "luukku4.jpg", "text": "❤️Olin TOSI ihastunu❤️"},
    5: {"image": "luukku5.jpg", "text": "❤️Tulit kylään mun luo❤️"},
    6: {"image": "luukku6.jpg", "text": "❤️söpöilyy hissis❤️"},
    7: {"image": "luukku7.jpg", "text": "❤️❤️ Hyvää synttärii rakkain Pinja❤️❤️ Sust on tullu iso tyttö!"},
    8: {"image": "luukku8.jpg", "text": "❤️Ikeas, tän jälkeen tuli hirvee ikävä ku lähit Vaasaan❤️"},
    9: {"image": "luukku9.jpg", "text": "❤️Olin ihan rakastunu suhun jo❤️"},
    10: {"image": "luukku10.jpg", "text": "❤️Luontokuvaa Vaasas❤️"},
    11: {"image": "luukku11.jpg", "text": "❤️Vaasan pelätyimmät❤️"},
    12: {"image": "luukku12.jpg", "text": "❤️Dataniskat❤️"},
    13: {"image": "luukku13.jpg", "text": "❤️Hyvää jädee❤️"},
    14: {"image": "luukku14.jpg", "text": "❤️Olit vihdoin muuttanu❤️"},
    15: {"image": "luukku15.jpg", "text": "❤️Kuopioon lähtö, maailman söpöin❤️"},
    16: {"image": "luukku16.jpg", "text": "❤️aamukuva hattivatist❤️"},
    17: {"image": "luukku17.jpg", "text": "❤️menos tekee henkirikosta❤️"},
    18: {"image": "luukku18.jpg", "text": "❤️Akrobatiaa❤️"},
    19: {"image": "luukku19.jpg", "text": "❤️söpöilee metriksel❤️"},
    20: {"image": "luukku20.jpg", "text": "❤️YEE-HAW❤️"},
    21: {"image": "luukku21.jpg", "text": "❤️Eimitää hajuu mis seikkailtiin❤️"},
    22: {"image": "luukku22.jpg", "text": "❤️mun nallekarhu❤️"},
    23: {"image": "luukku23.jpg", "text": "❤️Rakastavaiset❤️"},
    24: {"image": "luukku24.jpg", "text": "❤️HYVÄÄ JOULUA PINJA! Toivottavasti päästään viettää pian joulua yhdessä. Et tiiäkkään kuinka paljon rakastan sua❤️"}
}

# Luukut
for row in range(4):
    cols = st.columns(6)

    for col in range(6):
        day = row * 6 + col + 1

        with cols[col]:

            if day in st.session_state.opened_days:
                label = f"✅ {day}"

            elif day <= today:
                label = f"🎁 {day}"

            else:
                label = f"🔒 {day}"

            if day <= today:
                if st.button(label, key=f"day_{day}"):

                    st.session_state.opened = day

                    if day not in st.session_state.opened_days:
                        st.session_state.opened_days.append(day)

            else:
                st.button(
                    label,
                    key=f"locked_{day}",
                    disabled=True
                )

# Näytä yllätys
# Näytä yllätys
if st.session_state.opened is not None:

    day = st.session_state.opened

    st.markdown("---")

    st.markdown(
        f"""
        <div class='door'>
            <h1>🎄 {day}. joulukuuta 🎄</h1>
        </div>
        """,
        unsafe_allow_html=True
    )
    col1, col2, col3 = st.columns([1, 3, 1])
    with col2:
        st.image(
            surprises[day]["image"],
            width=500
        )

    st.markdown(
        f"## {surprises[day]['text']}"
    )

# Alatunniste
st.markdown("---")

st.markdown(
    """
    <div class="footer">
        ❤️ Made with love, Markus ❤️
    </div>
    """,
    unsafe_allow_html=True
)