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
    for index, letter in enumerate(plaintext):
        key_index = index % len(keyword)
        key_letter = keyword[key_index]
        shift = ord(key_letter.upper()) - ord("A")
        if "A" <= letter <= "Z":
            new_code = ((ord(letter) - ord("A") + shift) % 26) + ord("A")
        elif "a" <= letter <= "z":
            new_code = ((ord(letter) - ord("a") + shift) % 26) + ord("a")
        else:
            new_code = ord(letter)
        ciphertext += chr(new_code)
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
    for index, letter in enumerate(ciphertext):
        key_index = index % len(keyword)
        key_letter = keyword[key_index]
        shift = ord(key_letter.upper()) - ord("A")
        if "A" <= letter <= "Z":
            new_code = ((ord(letter) - ord("A") - shift) % 26) + ord("A")
        elif "a" <= letter <= "z":
            new_code = ((ord(letter) - ord("a") - shift) % 26) + ord("a")
        else:
            new_code = ord(letter)
        plaintext += chr(new_code)
    return plaintext
