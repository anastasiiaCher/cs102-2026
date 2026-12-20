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
    ## ord() - код символа. ord('A') -> 65, ord('Z') -> 90
    ## z - 25, счет с 0, всего 26
    for letter in plaintext:
        if "A" <= letter <= "Z":
            base = ord("A")
        elif "a" <= letter <= "z":
            base = ord("a")
        else:
            ciphertext += letter
            continue
        pos = (ord(letter) - base + shift) % 26
        ciphertext += chr(base + pos)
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
    plaintext = encrypt_caesar(ciphertext, -shift)
    return plaintext
