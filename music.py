FRERE_JACQUES = [
    60,
    62,
    64,
    60,
    60,
    62,
    64,
    60,
    64,
    65,
    67,
    None,
    64,
    65,
    67,
    None,
]


def transpose(melody, n):
    return [x + n if x is not None else None for x in melody]


def retrograde(melody):
    return list(reversed(melody))


def invert(melody):
    axis = None
    for x in melody:
        if x is not None:
            axis = x
            break

    return [axis - (x - axis) if x is not None else None for x in melody]


def delay(melody, k):
    return [None] * k + melody


def make_canon(theme, k, n, inverted=False, reversed_=False):
    follower = theme
    if reversed_:
        follower = retrograde(follower)
    if inverted:
        follower = invert(follower)
    follower = transpose(follower, n)
    follower = delay(follower, k)

    leader = theme + [None] * k
    return leader, follower


if __name__ == "__main__":
    leader, follower = make_canon(FRERE_JACQUES, 4, 0)
    for a, b in zip(leader, follower):
        print(a, b)
