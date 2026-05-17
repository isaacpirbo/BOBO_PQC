# Post-Quantum Encryption Algorithm

A post-quantum encryption algorithm implementation for educational purposes, featuring key generation, encryption/decryption, and digital signatures.

[🇨🇳 中文](README_zh.md) | [🇺🇸 English](README.md)

---

## Features

- **Key Generation** - Generate public and private key pairs
- **Single Bit Encryption** - Encrypt and decrypt individual bits
- **String Encryption** - Encrypt and decrypt complete strings
- **Digital Signatures** - Sign and verify messages

## Technical Implementation

### Algorithm Parameters
- N = 256 - Polynomial dimension
- Q = 8192 - Modulus
- HALF_Q = Q // 2 - Used for message encoding

### Core Components
1. **Noise Sampling** - Generate small noise in range [-2, 2]
2. **Polynomial Multiplication** - Cyclic convolution based on x^N+1
3. **Polynomial Addition/Subtraction** - Element-wise operations

### Encryption Principles
- Message encoding: 0 → 0, 1 → HALF_Q
- Decryption uses average calculation to determine original bits
- Supports UTF-8 string encryption

## Usage

### 1. Generate Keys

```python
from pq_encryption import key_gen

pub_key, pri_key = key_gen()
```

### 2. Single Bit Encryption

```python
from pq_encryption import encrypt, decrypt

# Encrypt
cipher = encrypt(pub_key, 1)

# Decrypt
bit = decrypt(pri_key, cipher)
```

### 3. String Encryption

```python
from pq_encryption import encrypt_string, decrypt_string

# Encrypt string
message = "Hello World"
cipher = encrypt_string(pub_key, message)

# Decrypt string
decrypted = decrypt_string(pri_key, cipher)
```

### 4. Sign and Verify

```python
from pq_encryption import sign, verify

# Sign
signature = sign(pri_key, "message content")

# Verify
is_valid = verify(pub_key, pri_key, "message content", signature)
```

## Testing

```bash
python pq_encryption.py
```

Example output:

```
Key generation completed

--- Single Bit Encryption Test ---
Original bit:0 Decrypted:0 [OK]
Original bit:1 Decrypted:1 [OK]

--- String Encryption Test ---
Original: 'Hello' -> Decrypted: 'Hello' [OK]
Original: '你好' -> Decrypted: '你好' [OK]
Original: '后量子加密算法' -> Decrypted: '后量子加密算法' [OK]
Original: 'Quantum-safe Cryptography' -> Decrypted: 'Quantum-safe Cryptography' [OK]

--- Signature Test ---
Signature verification result: True [OK]

--- Tampering Test ---
Tampered message signature verification: False [OK]
```

## Project Structure

```
├── pq_encryption.py    # Main algorithm implementation
├── README.md          # English documentation
└── README_zh.md       # Chinese documentation
```

## Requirements

- Python 3.x
- No additional dependencies (only uses standard libraries: random, hashlib)

## ⚠️ Disclaimer

This implementation is for **educational and research purposes only**. It is not recommended for production use. Real post-quantum encryption algorithms require rigorous security analysis and standardization processes.

## References

- CRYSTALS-Kyber Post-Quantum Key Encapsulation Mechanism
- NIST Post-Quantum Cryptography Standardization Project
