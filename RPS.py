# RPS.py

def player(prev_play, opponent_history=[]):
    # Store opponent moves
    if prev_play != "":
        opponent_history.append(prev_play)

    # First few moves → play "R" para safe
    if len(opponent_history) < 5:
        return "R"

    # Frequency analysis + pattern matching
    pattern_length = 3
    patterns = {}

    # Build pattern dictionary
    for i in range(len(opponent_history) - pattern_length):
        pattern = "".join(opponent_history[i:i + pattern_length])
        next_move = opponent_history[i + pattern_length]

        if pattern not in patterns:
            patterns[pattern] = {"R": 0, "P": 0, "S": 0}

        patterns[pattern][next_move] += 1

    # Get the most recent pattern
    recent_pattern = "".join(opponent_history[-pattern_length:])

    # Predict opponent next move based on history
    if recent_pattern in patterns:
        predicted_move = max(patterns[recent_pattern], key=patterns[recent_pattern].get)
    else:
        predicted_move = "R"

    # Counter the predicted move
    counter = {"R": "P", "P": "S", "S": "R"}

    return counter[predicted_move]
