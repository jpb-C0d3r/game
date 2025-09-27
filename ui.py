"""
Streamlit UI for Number Guessing Game
"""

import streamlit as st
from game import NumberGuessGame

# initialize game in session_state
if "game" not in st.session_state:
    st.session_state.game = NumberGuessGame()

st.set_page_config(page_title="Guessing Game", page_icon="🎲", layout="centered")
st.title("Number Guessing Game 🎲")
st.caption("I'm thinking of a number between 1 and 20.")

if not st.session_state.game.is_over:
    guess = st.number_input("Enter your guess:", min_value=1, max_value=20, step=1)
    if st.button("Submit Guess"):
        result = st.session_state.game.guess(int(guess))
        st.write(result)
else:
    st.success(f"Game over! Secret was {st.session_state.game.secret}.")
    if st.button("Play Again"):
        st.session_state.game = NumberGuessGame()
