import hashlib


def generate_hash(text: str) -> str:
    """
        Generate a SHA-256 hash for the given text.

        Args:
            text (str): The input string to hash.

        Returns:
            str: The hexadecimal representation of the SHA-256 hash of the input text.
    """
    return hashlib.sha256(text.encode("utf-8")).hexdigest()
