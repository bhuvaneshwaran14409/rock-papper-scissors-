import streamlit as st
import random

# -------------------------------
# PAGE CONFIGURATION
# -------------------------------
st.set_page_config(
    page_title="Rock Paper Scissors",
    page_icon="🏆",
    layout="centered"
)

st.title("✊ ROCK PAPER SCISSORS ✋")
st.subheader("🏆 5 Round Championship")

# -------------------------------
# GAME SETTINGS
# -------------------------------
moves = ["Rock", "Paper", "Scissors"]

emoji = {
    "Rock": "✊",
    "Paper": "✋",
    "Scissors": "✌️"
}

# Which move beats which?
beats = {
    "Rock": "Scissors",
    "Paper": "Rock",
    "Scissors": "Paper"
}

# -------------------------------
# SESSION STATE
# -------------------------------
if "round" not in st.session_state:
    st.session_state.round = 0
    st.session_state.player_wins = 0
    st.session_state.computer_wins = 0
    st.session_state.draws = 0
    st.session_state.history = []
    st.session_state.game_over = False
    st.session_state.last_player = None
    st.session_state.last_computer = None
    st.session_state.message = "Choose your move to begin!"

# -------------------------------
# COMPUTER AI
# -------------------------------
def computer_move(difficulty):

    history = st.session_state.history

    # Easy: Completely random
    if difficulty == "Easy":
        return random.choice(moves)

    # If no history, choose randomly
    if not history:
        return random.choice(moves)

    # Find the player's most frequent move
    counts = {
        move: history.count(move)
        for move in moves
    }

    most_used = max(counts, key=counts.get)

    # Medium: 60% chance of predicting
    # Hard: 90% chance of predicting
    chance = 0.60 if difficulty == "Medium" else 0.90

    if random.random() < chance:
        # Select the move that beats player's
        # most frequently used move
        for computer_choice, player_choice in beats.items():
            if player_choice == most_used:
                return computer_choice

    return random.choice(moves)


# -------------------------------
# PLAY GAME
# -------------------------------
def play_round(player_choice):

    if st.session_state.game_over:
        return

    difficulty = st.session_state.difficulty

    ai_choice = computer_move(difficulty)

    st.session_state.last_player = player_choice
    st.session_state.last_computer = ai_choice

    st.session_state.history.append(player_choice)

    st.session_state.round += 1

    # Check winner
    if player_choice == ai_choice:

        st.session_state.draws += 1
        result = "🤝 Round Draw!"

    elif beats[player_choice] == ai_choice:

        st.session_state.player_wins += 1
        result = "🎉 You Won This Round!"

    else:

        st.session_state.computer_wins += 1
        result = "💻 Computer Won This Round!"

    # Check final round
    if st.session_state.round == 5:

        st.session_state.game_over = True

        if st.session_state.player_wins > st.session_state.computer_wins:
            st.session_state.message = "🏆 YOU ARE THE CHAMPION!"

        elif st.session_state.computer_wins > st.session_state.player_wins:
            st.session_state.message = "🤖 COMPUTER IS THE CHAMPION!"

        else:
            st.session_state.message = "🤝 THE CHAMPIONSHIP IS A DRAW!"

    else:
        st.session_state.message = result


# -------------------------------
# DIFFICULTY SELECTION
# -------------------------------
st.subheader("🤖 Select Difficulty")

if "difficulty" not in st.session_state:
    st.session_state.difficulty = "Easy"

difficulty = st.selectbox(
    "Choose AI difficulty",
    ["Easy", "Medium", "Hard"],
    index=["Easy", "Medium", "Hard"].index(
        st.session_state.difficulty
    ),
    disabled=st.session_state.round > 0
)

st.session_state.difficulty = difficulty

if difficulty == "Easy":
    st.info("🟢 Easy: Computer selects random moves.")

elif difficulty == "Medium":
    st.info("🟡 Medium: Computer predicts your common move 60% of the time.")

else:
    st.warning("🔴 Hard: Computer predicts your common move 90% of the time.")

# -------------------------------
# ROUND PROGRESS
# -------------------------------
st.subheader(
    f"Round {st.session_state.round + 1} / 5"
    if not st.session_state.game_over
    else "Championship Completed!"
)

st.progress(st.session_state.round / 5)

# -------------------------------
# PLAYER MOVES
# -------------------------------
st.subheader("Choose Your Move")

col1, col2, col3 = st.columns(3)

.computer_wins} | "
        f"Draws: {st.session_state.draws}"
)
import streamlit as st
import random

# -------------------------------
# PAGE CONFIGURATION
# -------------------------------
st.set_page_config(
    page_title="Rock Paper Scissors",
    page_icon="🏆",
    layout="centered"
)

st.title("✊ ROCK PAPER SCISSORS ✋")
st.subheader("🏆 5 Round Championship")

# -------------------------------
# GAME SETTINGS
# -------------------------------
moves = ["Rock", "Paper", "Scissors"]

emoji = {
    "Rock": "✊",
    "Paper": "✋",
    "Scissors": "✌️"
}

# Which move beats which?
beats = {
    "Rock": "Scissors",
    "Paper": "Rock",
    "Scissors": "Paper"
}

# -------------------------------
# SESSION STATE
# -------------------------------
if "round" not in st.session_state:
    st.session_state.round = 0
    st.session_state.player_wins = 0
    st.session_state.computer_wins = 0
    st.session_state.draws = 0
    st.session_state.history = []
    st.session_state.game_over = False
    st.session_state.last_player = None
    st.session_state.last_computer = None
    st.session_state.message = "Choose your move to begin!"

# -------------------------------
# COMPUTER AI
# -------------------------------
def computer_move(difficulty):

    history = st.session_state.history

    # Easy: Completely random
    if difficulty == "Easy":
        return random.choice(moves)

    # If no history, choose randomly
    if not history:
        return random.choice(moves)

    # Find the player's most frequent move
    counts = {
        move: history.count(move)
        for move in moves
    }

    most_used = max(counts, key=counts.get)

    # Medium: 60% chance of predicting
    # Hard: 90% chance of predicting
    chance = 0.60 if difficulty == "Medium" else 0.90

    if random.random() < chance:
        # Select the move that beats player's
        # most frequently used move
        for computer_choice, player_choice in beats.items():
            if player_choice == most_used:
                return computer_choice

    return random.choice(moves)


# -------------------------------
# PLAY GAME
# -------------------------------
def play_round(player_choice):

    if st.session_state.game_over:
        return

    difficulty = st.session_state.difficulty

    ai_choice = computer_move(difficulty)

    st.session_state.last_player = player_choice
    st.session_state.last_computer = ai_choice

    st.session_state.history.append(player_choice)

    st.session_state.round += 1

    # Check winner
    if player_choice == ai_choice:

        st.session_state.draws += 1
        result = "🤝 Round Draw!"

    elif beats[player_choice] == ai_choice:

        st.session_state.player_wins += 1
        result = "🎉 You Won This Round!"

    else:

        st.session_state.computer_wins += 1
        result = "💻 Computer Won This Round!"

    # Check final round
    if st.session_state.round == 5:

        st.session_state.game_over = True

        if st.session_state.player_wins > st.session_state.computer_wins:
            st.session_state.message = "🏆 YOU ARE THE CHAMPION!"

        elif st.session_state.computer_wins > st.session_state.player_wins:
            st.session_state.message = "🤖 COMPUTER IS THE CHAMPION!"

        else:
            st.session_state.message = "🤝 THE CHAMPIONSHIP IS A DRAW!"

    else:
        st.session_state.message = result


# -------------------------------
# DIFFICULTY SELECTION
# -------------------------------
st.subheader("🤖 Select Difficulty")

if "difficulty" not in st.session_state:
    st.session_state.difficulty = "Easy"

difficulty = st.selectbox(
    "Choose AI difficulty",
    ["Easy", "Medium", "Hard"],
    index=["Easy", "Medium", "Hard"].index(
        st.session_state.difficulty
    ),
    disabled=st.session_state.round > 0
)

st.session_state.difficulty = difficulty

if difficulty == "Easy":
    st.info("🟢 Easy: Computer selects random moves.")

elif difficulty == "Medium":
    st.info("🟡 Medium: Computer predicts your common move 60% of the time.")

else:
    st.warning("🔴 Hard: Computer predicts your common move 90% of the time.")

# -------------------------------
# ROUND PROGRESS
# -------------------------------
st.subheader(
    f"Round {st.session_state.round + 1} / 5"
    if not st.session_state.game_over
    else "Championship Completed!"
)

st.progress(st.session_state.round / 5)

# -------------------------------
# PLAYER MOVES
# -------------------------------
st.subheader("Choose Your Move")

col1, col2, col3 = st.columns(3)

.computer_wins} | "
        f"Draws: {st.session_state.draws}"
)
import streamlit as st
import random

# -------------------------------
# PAGE CONFIGURATION
# -------------------------------
st.set_page_config(
    page_title="Rock Paper Scissors",
    page_icon="🏆",
    layout="centered"
)

st.title("✊ ROCK PAPER SCISSORS ✋")
st.subheader("🏆 5 Round Championship")

# -------------------------------
# GAME SETTINGS
# -------------------------------
moves = ["Rock", "Paper", "Scissors"]

emoji = {
    "Rock": "✊",
    "Paper": "✋",
    "Scissors": "✌️"
}

# Which move beats which?
beats = {
    "Rock": "Scissors",
    "Paper": "Rock",
    "Scissors": "Paper"
}

# -------------------------------
# SESSION STATE
# -------------------------------
if "round" not in st.session_state:
    st.session_state.round = 0
    st.session_state.player_wins = 0
    st.session_state.computer_wins = 0
    st.session_state.draws = 0
    st.session_state.history = []
    st.session_state.game_over = False
    st.session_state.last_player = None
    st.session_state.last_computer = None
    st.session_state.message = "Choose your move to begin!"

# -------------------------------
# COMPUTER AI
# -------------------------------
def computer_move(difficulty):

    history = st.session_state.history

    # Easy: Completely random
    if difficulty == "Easy":
        return random.choice(moves)

    # If no history, choose randomly
    if not history:
        return random.choice(moves)

    # Find the player's most frequent move
    counts = {
        move: history.count(move)
        for move in moves
    }

    most_used = max(counts, key=counts.get)

    # Medium: 60% chance of predicting
    # Hard: 90% chance of predicting
    chance = 0.60 if difficulty == "Medium" else 0.90

    if random.random() < chance:
        # Select the move that beats player's
        # most frequently used move
        for computer_choice, player_choice in beats.items():
            if player_choice == most_used:
                return computer_choice

    return random.choice(moves)


# -------------------------------
# PLAY GAME
# -------------------------------
def play_round(player_choice):

    if st.session_state.game_over:
        return

    difficulty = st.session_state.difficulty

    ai_choice = computer_move(difficulty)

    st.session_state.last_player = player_choice
    st.session_state.last_computer = ai_choice

    st.session_state.history.append(player_choice)

    st.session_state.round += 1

    # Check winner
    if player_choice == ai_choice:

        st.session_state.draws += 1
        result = "🤝 Round Draw!"

    elif beats[player_choice] == ai_choice:

        st.session_state.player_wins += 1
        result = "🎉 You Won This Round!"

    else:

        st.session_state.computer_wins += 1
        result = "💻 Computer Won This Round!"

    # Check final round
    if st.session_state.round == 5:

        st.session_state.game_over = True

        if st.session_state.player_wins > st.session_state.computer_wins:
            st.session_state.message = "🏆 YOU ARE THE CHAMPION!"

        elif st.session_state.computer_wins > st.session_state.player_wins:
            st.session_state.message = "🤖 COMPUTER IS THE CHAMPION!"

        else:
            st.session_state.message = "🤝 THE CHAMPIONSHIP IS A DRAW!"

    else:
        st.session_state.message = result


# -------------------------------
# DIFFICULTY SELECTION
# -------------------------------
st.subheader("🤖 Select Difficulty")

if "difficulty" not in st.session_state:
    st.session_state.difficulty = "Easy"

difficulty = st.selectbox(
    "Choose AI difficulty",
    ["Easy", "Medium", "Hard"],
    index=["Easy", "Medium", "Hard"].index(
        st.session_state.difficulty
    ),
    disabled=st.session_state.round > 0
)

st.session_state.difficulty = difficulty

if difficulty == "Easy":
    st.info("🟢 Easy: Computer selects random moves.")

elif difficulty == "Medium":
    st.info("🟡 Medium: Computer predicts your common move 60% of the time.")

else:
    st.warning("🔴 Hard: Computer predicts your common move 90% of the time.")

# -------------------------------
# ROUND PROGRESS
# -------------------------------
st.subheader(
    f"Round {st.session_state.round + 1} / 5"
    if not st.session_state.game_over
    else "Championship Completed!"
)

st.progress(st.session_state.round / 5)


# -------------------------------
# PLAYER MOVES
# -------------------------------
st.subheader("Choose Your Move")

col1, col2, col3 = st.columns(3)

with col1:
    st.button(
        "✊ Rock",
        on_click=play_round,
        args=("Rock",),
        use_container_width=True,
        disabled=st.session_state.game_over
    )

with col2:
    st.button(
        "✋ Paper",
        on_click=play_round,
        args=("Paper",),
        use_container_width=True,
        disabled=st.session_state.game_over
    )

with col3:
    st.button(
        "✌️ Scissors",
        on_click=play_round,
        args=("Scissors",),
        use_container_width=True,
        disabled=st.session_state.game_over
    )

st.divider()

# Last round result
st.subheader("Round Result")
st.info(st.session_state.message)

if st.session_state.last_player is not None:
    st.write(
        "Your move:",
        emoji[st.session_state.last_player]
    )
    st.write(
        "Computer move:",
        emoji[st.session_state.last_computer]
    )

# Scoreboard
st.divider()
st.subheader("🏆 Championship Scoreboard")

score1, score2, score3 = st.columns(3)

score1.metric("You", st.session_state.player_wins)
score2.metric("Computer", st.session_state.computer_wins)
score3.metric("Draws", st.session_state.draws)

# Final winner
if st.session_state.game_over:
    st.divider()
    st.header("🏆 FINAL CHAMPION")
    st.success(st.session_state.message)

    if st.session_state.player_wins > st.session_state.computer_wins:
        st.balloons()
        
# -------------------------------
# RESET GAME
# -------------------------------
st.divider()

if st.button("🔄 Play New Championship",
             use_container_width=True):

    for key in list(st.session_state.keys()):
        del st.session_state[key]

    st.rerun()

st.caption("Developed using Python and Streamlit")
  
