"""
Find the blake2b hash digests from a list of traits to retrieve the unique identifier.
"""

import hashlib
import requests

TRAITS = [
    "Craftsman",
    "Pragmatic",
    "Curious",
    "Methodical",
    "Driven",
    "Collaborator"
]
KEY = b'Close-67476db5'

digests = []


def get_blake2b_hex_digest(trait):
    """
    Calculates a lowercase hexadecimal blake2b hash digest for given trait data.
    """
    data_bytes = trait.encode('utf-8')
    h = hashlib.blake2b(key=KEY, digest_size=64)
    h.update(data_bytes)
    return h.hexdigest()


def main():
    """
    Main function to execute the hashing and API call.
    """

    # build the digest hash list.
    for trait in TRAITS:
        hex_digest = get_blake2b_hex_digest(trait)
        digests.append(hex_digest)

    print(f"The digest: {digests}")

    # retrieve the ID from the API.
    res = requests.post(
        "https://api.close.com/buildwithus/",
        json=digests
    )
    print(f"The result {res}: {res.text}")


main()
