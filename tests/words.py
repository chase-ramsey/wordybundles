"""Made-up words, to bring a bundle up to the size a test needs."""

import itertools


def filler(fives: int, threes: int) -> tuple[str, ...]:
    """Words like `qqxzq`, in neither the dictionary nor WordyBin. Every call starts from the same."""
    made = [
        ["".join(letters) for letters in itertools.product("qxz", repeat=length)]
        for length in (5, 3)
    ]
    assert fives <= len(made[0]) and threes <= len(made[1])
    return (*made[0][:fives], *made[1][:threes])
