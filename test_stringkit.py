from stringkit import reverse, is_palindrome, word_count


def test_reverse():
    assert reverse("abc") == "cba"


def test_is_palindrome():
    assert is_palindrome("Anna")
    assert not is_palindrome("Python")


def test_word_count():
    assert word_count("hallo welt") == 2


def test_word_count_empty_string():
    assert word_count("") == 0
