# test_app.py
from app import is_palindrome, reverse_string

def test_reverse_string():
    assert reverse_string("hello") == "olleh"
    assert reverse_string("") == ""
    assert reverse_string("a") == "a"

def test_is_palindrome_true_cases():
    assert is_palindrome("madam")
    assert is_palindrome("Racecar")
    assert is_palindrome("A man, a plan, a canal, Panama")

def test_is_palindrome_false_cases():
    assert not is_palindrome("hello")
    assert not is_palindrome("python")
    assert not is_palindrome("openai")
