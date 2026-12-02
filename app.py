
import streamlit as st
import random


# Page configuration
st.set_page_config(
    page_title="Number Guessing Game",
    page_icon="🎯"
)

st.title("🎯 Number Guessing Game")
st.write("Welcome to the Number Guessing Game!")


# Initialize session state
if "game_started" not in st.session_state:
    st.session_state.game_started = False

if "secret_number" not in st.session_state:
    st.session_state.secret_number = None

if "attempts" not in st.session_state:
    st.session_state.attempts = 0

if "max_range" not in st.session_state:
    st.session_state.max_range = 50

if "max_attempts" not in st.session_state:
    st.session_state.max_attempts = 8

if "game_over" not in st.session_state:
    st.session_state.game_over = False

if "message" not in st.session_state:
    st.session_state.message = ""


# Difficulty selection
difficulty = st.selectbox(
    "Select difficulty",
    [
        "Easy (1-50, 8 attempts)",
        "Medium (1-100, 6 attempts)",
        "Hard (1-500, 5 attempts)"
    ]
)


# Convert difficulty into range and attempts
if difficulty.startswith("Easy"):
    selected_range = 50
    selected_attempts = 8
elif difficulty.startswith("Medium"):
    selected_range = 100
    selected_attempts = 6
else:
    selected_range = 500
    selected_attempts = 5


# Start / restart game
if st.button("🎮 Start New Game"):

    st.session_state.max_range = selected_range
    st.session_state.max_attempts = selected_attempts
    st.session_state.secret_number = random.randint(1, selected_range)
    st.session_state.attempts = 0
    st.session_state.game_over = False
    st.session_state.game_started = True
    st.session_state.message = ""

    st.rerun()


# Game interface
if st.session_state.game_started:

    max_range = st.session_state.max_range
    max_attempts = st.session_state.max_attempts
    attempts = st.session_state.attempts

    st.info(
        f"I am thinking of a number between 1 and {max_range}. "
        f"You have {max_attempts} attempts."
    )

    # Show attempts
    st.write(
        f"### Attempts remaining: "
        f"{max_attempts - attempts}"
    )

    # Guess input
    guess = st.number_input(
        f"Enter your guess (1-{max_range})",
        min_value=1,
        max_value=max_range,
        step=1
    )

    # Submit guess
    if st.button("Submit Guess") and not st.session_state.game_over:

        st.session_state.attempts += 1

        if guess < st.session_state.secret_number:

            st.session_state.message = "🔽 Too low! Enter a higher number."

        elif guess > st.session_state.secret_number:

            st.session_state.message = "🔼 Too high! Enter a lower number."

        else:

            st.session_state.message = (
                "🎉 Congratulations! You found the correct number!"
            )

            st.session_state.game_over = True

        # Check if attempts are finished
        if (
            st.session_state.attempts >= max_attempts
            and guess != st.session_state.secret_number
        ):

            st.session_state.message = (
                f"❌ Game over! The secret number was "
                f"{st.session_state.secret_number}."
            )

            st.session_state.game_over = True

        st.rerun()


    # Display message
    if st.session_state.message:

        if "Congratulations" in st.session_state.message:
            st.success(st.session_state.message)

        elif "Game over" in st.session_state.message:
            st.error(st.session_state.message)

        else:
            st.warning(st.session_state.message)


    # Restart button
    if st.session_state.game_over:

        if st.button("🔄 Play Again"):

            st.session_state.max_range = selected_range
            st.session_state.max_attempts = selected_attempts
            st.session_state.secret_number = random.randint(
                1, selected_range
            )
            st.session_state.attempts = 0
            st.session_state.game_over = False
            st.session_state.message = ""

            st.rerun()

