import streamlit as st
import numpy as np

st.set_page_config(page_title="Tic Tac Toe", page_icon="🎮", layout="centered")

# -------------------- STYLING --------------------

st.markdown("""
<style>

.stApp {
    background: linear-gradient(to right, #0f172a, #1e3a8a, #2563eb);
    color: white;
}

/* Main Title */
.title {
    text-align: center;
    font-size: 55px;
    font-weight: bold;
    color: white;
    margin-bottom: 20px;
}

/* Player Text */
.player-text {
    text-align: center;
    font-size: 28px;
    font-weight: bold;
    color: #facc15;
    margin-bottom: 20px;
}

/* Glass container */
.block-container {
    padding-top: 2rem;
}

/* Buttons */
div.stButton > button {
    height: 100px;
    width: 100px;
    font-size: 40px;
    font-weight: bold;
    border-radius: 20px;
    border: none;
    background: rgba(255,255,255,0.15);
    backdrop-filter: blur(10px);
    color: white;
    transition: 0.3s;
}

div.stButton > button:hover {
    background: rgba(255,255,255,0.3);
    transform: scale(1.05);
}

/* Winner Message */
.result {
    text-align: center;
    font-size: 35px;
    font-weight: bold;
    color: #22c55e;
    margin-top: 20px;
}

</style>
""", unsafe_allow_html=True)

# -------------------- SESSION STATE --------------------

if "board" not in st.session_state:
    st.session_state.board = np.zeros((3, 3), dtype=int)

if "current" not in st.session_state:
    st.session_state.current = 1

if "winner" not in st.session_state:
    st.session_state.winner = None


# -------------------- WINNER FUNCTION --------------------

def check_winner(b):

    if 3 in np.sum(b, axis=1) or 3 in np.sum(b, axis=0):
        return "X"

    if -3 in np.sum(b, axis=1) or -3 in np.sum(b, axis=0):
        return "O"

    if np.trace(b) == 3 or np.trace(np.fliplr(b)) == 3:
        return "X"

    if np.trace(b) == -3 or np.trace(np.fliplr(b)) == -3:
        return "O"

    if not 0 in b:
        return "DRAW"

    return None


# -------------------- MOVE FUNCTION --------------------

def make_move(row, col):

    if st.session_state.winner is not None:
        return

    if st.session_state.board[row, col] == 0:

        st.session_state.board[row, col] = st.session_state.current

        result = check_winner(st.session_state.board)

        if result is not None:
            st.session_state.winner = result
        else:
            st.session_state.current *= -1


# -------------------- UI --------------------

st.markdown('<div class="title">🎮 Tic Tac Toe</div>', unsafe_allow_html=True)

current_player = "X" if st.session_state.current == 1 else "O"

if st.session_state.winner is None:
    st.markdown(
        f'<div class="player-text">Current Player: {current_player}</div>',
        unsafe_allow_html=True
    )

symbols = {
    0: "",
    1: "❌",
    -1: "⭕"
}

board = st.session_state.board

# Center board
container = st.container()

with container:

    for i in range(3):

        cols = st.columns([1,1,1])

        for j in range(3):

            cols[j].button(
                symbols[board[i, j]],
                key=f"{i}-{j}",
                on_click=make_move,
                args=(i, j),
                use_container_width=True
            )


# -------------------- RESULT --------------------

if st.session_state.winner == "DRAW":

    st.markdown(
        '<div class="result">🤝 It\'s a Draw!</div>',
        unsafe_allow_html=True
    )

elif st.session_state.winner is not None:

    st.markdown(
        f'<div class="result">🏆 {st.session_state.winner} Wins!</div>',
        unsafe_allow_html=True
    )

# -------------------- RESTART BUTTON --------------------

st.write("")

if st.button("🔄 Restart Game", use_container_width=True):

    st.session_state.board = np.zeros((3, 3), dtype=int)
    st.session_state.current = 1
    st.session_state.winner = None

    st.rerun()