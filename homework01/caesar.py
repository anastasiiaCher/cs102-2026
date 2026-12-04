def encrypt_caesar(plaintext: str, shift: int = 3) -> str:
    """
    Encrypts plaintext using a Caesar cipher.
    >>> encrypt_caesar("PYTHON")
    'SBWKRQ'
    >>> encrypt_caesar("python")
    'sbwkrq'
    >>> encrypt_caesar("Python3.6")
    'Sbwkrq3.6'
    >>> encrypt_caesar("")
    ''
    """
    ciphertext = ""
    for letter in plaintext:
        if "A" <= letter <= "Z":
            position = ((ord(letter) - ord("A") + shift) % 26) + ord("A")
        elif "a" <= letter <= "z":
            position = ((ord(letter) - ord("a") + shift) % 26) + ord("a")
        else:
            position = ord(letter)
        ciphertext += chr(position)
    return ciphertext


def decrypt_caesar(ciphertext: str, shift: int = 3) -> str:
    """
    Decrypts a ciphertext using a Caesar cipher.
    >>> decrypt_caesar("SBWKRQ")
    'PYTHON'
    >>> decrypt_caesar("sbwkrq")
    'python'
    >>> decrypt_caesar("Sbwkrq3.6")
    'Python3.6'
    >>> decrypt_caesar("")
    ''
    """
    plaintext = ""
    for letter in ciphertext:
        if "A" <= letter <= "Z":
            position = ((ord(letter) - ord("A") - shift) % 26) + ord("A")
        elif "a" <= letter <= "z":
            position = ((ord(letter) - ord("a") - shift) % 26) + ord("a")
        else:
            position = ord(letter)
        plaintext += chr(position)
    return plaintext
