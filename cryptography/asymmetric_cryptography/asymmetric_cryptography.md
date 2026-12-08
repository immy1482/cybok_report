###  Asymmetric Cryptography 

**COURSE COMPLETED**

------------------------------------------------------------------------

## Course details

  --------------------- ---------------------------------------
  **Platform**          [CryptoHack](https://cryptohack.org/)
  **Course**            Asymmetric Cryptography
  **Status**            Completed ✓
  **Completion date**   4 December 2026
  **Focus**             Public-key cryptography, RSA and mathematical
                        foundations
  --------------------- ---------------------------------------

## What I worked through

During this section, I explored asymmetric cryptography and the
mathematical principles behind public-key encryption. I worked through
practical challenges involving RSA, modular arithmetic and the
relationship between public and private keys.

- **Asymmetric cryptography** --- understanding how public and private
  key pairs are used to encrypt and decrypt information.
- **Public and private keys** --- exploring the different purposes of
  each key and why private keys must remain confidential.
- **RSA fundamentals** --- understanding how RSA uses large prime
  numbers and mathematical operations to provide secure communication.
- **Prime factorisation** --- exploring how the difficulty of factoring
  large integers contributes to RSA's security.
- **Modular arithmetic** --- working with remainders and modular
  operations used in RSA encryption and decryption.
- **RSA key generation** --- understanding how the modulus, public
  exponent and private exponent are related.
- **RSA encryption and decryption** --- exploring how plaintext is
  transformed into ciphertext and recovered using the corresponding
  key.
- **Cryptographic vulnerabilities** --- investigating how weaknesses
  in mathematical implementations or key generation can compromise
  RSA security.

## Python toolkit

Some of the Python functions and libraries useful for working through
asymmetric cryptography challenges:

  -----------------------------------------------------------------------
  Function / library                  What it does
  ----------------------------------- -----------------------------------
  `pow()`                             Performs exponentiation, with an
                                      optional modulus for efficient
                                      modular exponentiation.

  `int()`                             Converts values into integers,
                                      including hexadecimal
                                      representations.

  `bytes.fromhex()`                   Converts a hexadecimal string
                                      into bytes.

  `.hex()`                            Converts bytes into a hexadecimal
                                      string.

  `bytes_to_long()`                   Converts bytes into a large
                                      integer.

  `long_to_bytes()`                   Converts an integer into bytes.

  `Crypto.Util.number`                PyCryptodome utilities for prime
                                      generation and integer/byte
                                      conversions.

  `getPrime()`                        Generates a cryptographically
                                      suitable prime number.

  `inverse()`                          Calculates the modular
                                      multiplicative inverse of an
                                      integer.

  `math.gcd()`                        Calculates the greatest common
                                      divisor of two integers.
  -----------------------------------------------------------------------

## Key things I learned

- Asymmetric cryptography uses a pair of mathematically related keys
  rather than a single shared secret key.
- Public keys can be distributed openly, whereas private keys must be
  protected.
- RSA security relies on mathematical properties involving large
  prime numbers and integer factorisation.
- Modular arithmetic is fundamental to RSA encryption and decryption.
- The public exponent and private exponent have a mathematical
  relationship that allows encrypted information to be recovered.
- Python can simplify complex cryptographic calculations through
  modular exponentiation and specialised number-theory libraries.
- Poor key generation or implementation can introduce vulnerabilities,
  even when using an established cryptographic algorithm.

**Big takeaway:** asymmetric cryptography makes secure communication
possible without requiring two parties to exchange a shared secret
beforehand. Understanding RSA helped me appreciate how number theory
and modular arithmetic form the foundations of modern public-key
cryptography.