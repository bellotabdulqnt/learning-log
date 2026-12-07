from twttr import shorten


def test_vowels():
    assert shorten("twitter") == "twttr"
    assert shorten("TWITTER") == "TWTTR"


def test_numbers_and_punctuation():
    assert shorten("CS50") == "CS50"
    assert shorten("What's your name?") == "Wht's yr nm?"
