import random

from .models import Ball

OUTCOMES = [0, 1, 2, 3, 4, 6, "W"]


def play_ball(match):
    result = random.choice(OUTCOMES)

    last = match.balls.last()
    if last is None:
        seq = 1
    else:
        seq = last.seq + 1

    is_wicket = result == "W"
    runs = 0 if is_wicket else result

    return Ball.objects.create(
        match=match, seq=seq,
        runs=runs, is_wicket=is_wicket)