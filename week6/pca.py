
# Name: Prajwal Vasantha Kumar
# USN: 1BM24CS210
# Program: Parallel Cellular Algorithm
# Application: Cryptography

import hashlib

print("Name: Prajwal Vasantha Kumar")
print("USN: 1BM24CS210")
print("Program: Parallel Cellular Algorithm")
print("------------------------------------------")

# Input text and key
text = "Hello, cellular cryptography"
key = "cellular123"

# Generate initial cellular grid
def initialize_grid(key):
    seed = hashlib.sha256(key.encode()).digest()
    return [int(bit) for byte in seed for bit in format(byte, '08b')]

# Cellular automata using Rule 30
def update_grid(grid):
    new_grid = []

    n = len(grid)

    for i in range(n):
        left = grid[(i - 1) % n]
        center = grid[i]
        right = grid[(i + 1) % n]

        # Rule 30
        new_cell = left ^ (center | right)

        new_grid.append(new_cell)

    return new_grid

# Generate keystream
def generate_keystream(key, length):
    grid = initialize_grid(key)
    stream = []

    while len(stream) < length:

        byte_value = 0

        for i in range(8):
            byte_value = (byte_value << 1) | grid[i]

        stream.append(byte_value)

        # Update all cells simultaneously
        grid = update_grid(grid)

    return stream

# Encryption
def encrypt(message, key):
    data = message.encode()
    stream = generate_keystream(key, len(data))

    encrypted = []

    for i in range(len(data)):
        encrypted.append(data[i] ^ stream[i])

    return bytes(encrypted).hex()

# Decryption
def decrypt(cipher, key):
    data = bytes.fromhex(cipher)
    stream = generate_keystream(key, len(data))

    decrypted = []

    for i in range(len(data)):
        decrypted.append(data[i] ^ stream[i])

    return bytes(decrypted).decode(errors="replace")

# Main program
encrypted_text = encrypt(text, key)
decrypted_text = decrypt(encrypted_text, key)

# Wrong key demonstration
wrong_text = decrypt(encrypted_text, "wrongkey")

# Output
print("\nParallel Cellular Cryptography")
print("------------------------------------------")

print("Original Text:", text)

print("\nEncrypted Text:", encrypted_text)

print("\nDecrypted Text:", decrypted_text)

print("\nWrong Key Output:", wrong_text)

print("------------------------------------------")
