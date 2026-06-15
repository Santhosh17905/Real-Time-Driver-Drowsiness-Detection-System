def fatigue_score(
    blink_count,
    drowsy_events
):

    score = (
        blink_count * 0.1 +
        drowsy_events * 2
    )

    return score


def driver_status(score):

    if score < 3:
        return (
            "ATTENTIVE",
            (0,255,0)
        )

    elif score < 6:
        return (
            "WARNING",
            (0,255,255)
        )

    else:
        return (
            "DROWSY",
            (0,0,255)
        )