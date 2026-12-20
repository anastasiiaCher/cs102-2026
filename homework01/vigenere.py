from caesar import encrypt_caesar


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
    if not keyword:
        return plaintext
    ciphertext = ""
    for index, letter in enumerate(plaintext):
        key_letter = keyword[index % len(keyword)].upper()
        shift = ord(key_letter) - ord("A")
        ciphertext += encrypt_caesar(letter, shift)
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
    if not keyword:
        return ciphertext
    plaintext = ""
    for index, letter in enumerate(ciphertext):
        key_letter = keyword[index % len(keyword)].upper()
        shift = ord(key_letter) - ord("A")
        plaintext += encrypt_caesar(letter, -shift)
    return plaintext
