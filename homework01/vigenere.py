def encrypt_vigenere(plaintext: str, keyword: str) -> str:
    """
    Encrypts plaintext using a Vigenere cipher.
    >>> encrypt_vigenere("PYTHON", "A")
    'PYTHON'
    >>> encrypt_vigenere("python", "a")
    'python'
    >>> encrypt_vigenere("ATTACKATDAWN", "LEMON")
    'LXFOPVEFRNHR'
    """
    ciphertext = ""
    if not keyword or any(not ("a" <= char.lower() <= "z") for char in keyword):
        raise ValueError("Keyword must contain only English letters and cannot be empty.")
    for key_index, char in enumerate(plaintext):
        if "A" <= char <= "Z" or "a" <= char <= "z":
            base = ord("A") if "A" <= char <= "Z" else ord("a")
            shift = ord(keyword[key_index % len(keyword)].lower()) - ord("a")
            ciphertext += chr((ord(char) - base + shift) % 26 + base)
        else:
            ciphertext += char
    return ciphertext


def decrypt_vigenere(ciphertext: str, keyword: str) -> str:
    """
    Decrypts a ciphertext using a Vigenere cipher.
    >>> decrypt_vigenere("PYTHON", "A")
    'PYTHON'
    >>> decrypt_vigenere("python", "a")
    'python'
    >>> decrypt_vigenere("LXFOPVEFRNHR", "LEMON")
    'ATTACKATDAWN'
    """
    plaintext = ""
    if not keyword or any(not ("a" <= char.lower() <= "z") for char in keyword):
        raise ValueError("Keyword must contain only English letters and cannot be empty.")
    for key_index, char in enumerate(ciphertext):
        if "A" <= char <= "Z" or "a" <= char <= "z":
            base = ord("A") if "A" <= char <= "Z" else ord("a")
            shift = ord(keyword[key_index % len(keyword)].lower()) - ord("a")
            plaintext += chr((ord(char) - base - shift) % 26 + base)
        else:
            plaintext += char
    return plaintext
