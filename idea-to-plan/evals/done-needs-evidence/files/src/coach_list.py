def coach_list(players, answers):
    """Return (answered, missing): answered maps player -> answer, missing lists players with no answer."""
    answered = {p: answers[p] for p in players if p in answers}
    missing = [p for p in players if p in answers and answers[p] is None]
    return answered, missing
