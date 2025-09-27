# Number Guessing Game

A simple Python game where the computer picks a random number and you try to guess it.  
Includes both a console version and a Streamlit UI.

---

## Files
- `game.py` — core game logic.
- `ui.py` — Streamlit user interface.
- `requirements.txt` — dependencies for the UI.

---

## Run in Console

**python game.py**

(will need small wrapper if you want console play — currently only Streamlit UI is set up)

**Run with Streamlit**
1. Install requirements:
``
pip install -r requirements.txt
```
2. Run app:

```
streamlit run ui.py
```

**How to Play**
1. The computer picks a secret number between 1 and 20.
2. Enter your guess in the UI.
3. You’ll get hints (“Too high!” / “Too low!”) until you find the correct number.
4. When you guess correctly, you’ll see how many tries it took.
5. Click Play Again to restart.
