# app.py
def is_palindrome(text: str) -> bool:
    """
    Check if the given text is a palindrome.
    A palindrome reads the same backward as forward.
    """
    cleaned = ''.join(ch.lower() for ch in text if ch.isalnum())
    return cleaned == cleaned[::-1]


def reverse_string(text: str) -> str:
    """Return the reversed version of the given string."""
    return text[::-1]


if __name__ == "__main__":
    sample = "Madam"
    print(f"Original: {sample}")
    print(f"Reversed: {reverse_string(sample)}")
    print(f"Is palindrome? {is_palindrome(sample)}")
