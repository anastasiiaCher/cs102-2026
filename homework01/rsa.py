import random
from typing import Tuple


def is_prime(n: int) -> bool:
    """
    >>> is_prime(2)
    True
    >>> is_prime(11)
    True
    >>> is_prime(8)
    False
    """
    if n < 2:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True


def generate_keypair(p: int, q: int) -> Tuple[Tuple[int, int], Tuple[int, int]]:
    if not (is_prime(p) and is_prime(q)):
        raise ValueError("Both numbers must be prime.")
    elif p == q:
        raise ValueError("p and q cannot be equal")

    # n = pq
    n = p * q

    # phi = (p-1)(q-1)
    phi = (p - 1) * (q - 1)

    # Choose an integer e such that e and phi(n) are coprime
    e = random.randrange(1, phi)

    # Use Euclid's Algorithm to verify that e and phi(n) are comprime
    g = gcd(e, phi)
    while g != 1:
        e = random.randrange(1, phi)
        g = gcd(e, phi)

    # Use Extended Euclid's Algorithm to generate the private key
    d = multiplicative_inverse(e, phi)

    # Return public and private keypair
    # Public key is (e, n) and private key is (d, n)
    return ((e, n), (d, n))


def gcd(a: int, b: int) -> int:
    """
    >>> gcd(12, 15)
    3
    >>> gcd(3, 7)
    1
    """
    while b != 0:
        a, b = b, a % b
    return a


def multiplicative_inverse(e: int, phi: int) -> int:
    """
    >>> multiplicative_inverse(7, 40)
    23
    """
    s1, s2 = 1, 0
    m = phi
    while phi != 0:
        q, r = divmod(e, phi)
        e, phi = phi, r
        s1, s2 = s2, s1 - q * s2
    return s1 % m


def encrypt(pk: Tuple[int, int], plaintext: str) -> list:
    # Unpack the key into it's components
    e, n = pk
    # Convert each letter in the plaintext to numbers based on the character using a^e mod n
    cipher = [(ord(char) ** e) % n for char in plaintext]
    # Return the array of bytes
    return cipher


def decrypt(pk: Tuple[int, int], ciphertext: list) -> str:
    # Unpack the key into its components
    d, n = pk
    # Generate the plaintext based on the ciphertext and key using a^d mod n
    plain = [chr((char**d) % n) for char in ciphertext]
    # Return the array of bytes as a string
    return "".join(plain)
