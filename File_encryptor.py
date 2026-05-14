"""
============================================================
  File Encryption / Decryption Tool
  Codveda Technologies – Python Development Internship
  Intern  : Hagai John Mkawe  |  ID: CV/A1/69165
  Task    : Level 1 – Task 2
  Methods : Caesar Cipher  |  Fernet (AES-128) Encryption
============================================================
"""

import os
import sys

# ── Try to import Fernet; install automatically if missing ──
try:
    from cryptography.fernet import Fernet
    FERNET_AVAILABLE = True
except ImportError:
    FERNET_AVAILABLE = False


# ═══════════════════════════════════════════════════════════
#  CAESAR CIPHER  (no external dependencies)
# ═══════════════════════════════════════════════════════════

def caesar_encrypt(text: str, shift: int) -> str:
    """Encrypt plain text using Caesar cipher."""
    result = []
    for ch in text:
        if ch.isalpha():
            base = ord('A') if ch.isupper() else ord('a')
            result.append(chr((ord(ch) - base + shift) % 26 + base))
        else:
            result.append(ch)          # keep digits, spaces, symbols as-is
    return "".join(result)


def caesar_decrypt(text: str, shift: int) -> str:
    """Decrypt Caesar-cipher text (reverse shift)."""
    return caesar_encrypt(text, -shift)


# ═══════════════════════════════════════════════════════════
#  FERNET ENCRYPTION  (requires: pip install cryptography)
# ═══════════════════════════════════════════════════════════

def generate_fernet_key(key_file: str = "secret.key") -> bytes:
    """Generate and save a Fernet key, or load an existing one."""
    if os.path.exists(key_file):
        with open(key_file, "rb") as f:
            key = f.read()
        print(f"  [i] Existing key loaded from '{key_file}'")
    else:
        key = Fernet.generate_key()
        with open(key_file, "wb") as f:
            f.write(key)
        print(f"  [+] New key generated and saved to '{key_file}'")
    return key


def fernet_encrypt(data: bytes, key: bytes) -> bytes:
    return Fernet(key).encrypt(data)


def fernet_decrypt(data: bytes, key: bytes) -> bytes:
    return Fernet(key).decrypt(data)


# ═══════════════════════════════════════════════════════════
#  FILE HELPERS
# ═══════════════════════════════════════════════════════════

def read_file(path: str, mode: str = "r"):
    """Read a file in text ('r') or binary ('rb') mode."""
    if not os.path.exists(path):
        print(f"  [!] File not found: {path}")
        sys.exit(1)
    if os.path.isdir(path):
        print(f"  [!] '{path}' is a folder, not a file. Please provide a file path.")
        sys.exit(1)
    with open(path, mode, encoding=None if "b" in mode else "utf-8") as f:
        return f.read()


def write_file(path: str, data, mode: str = "w"):
    """Write data to a file in text ('w') or binary ('wb') mode."""
    with open(path, mode, encoding=None if "b" in mode else "utf-8") as f:
        f.write(data)
    print(f"  [✓] Saved → {path}")


def build_output_path(input_path: str, suffix: str) -> str:
    """Append a suffix before the file extension."""
    base, ext = os.path.splitext(input_path)
    return f"{base}{suffix}{ext}"


# ═══════════════════════════════════════════════════════════
#  CAESAR  –  encrypt / decrypt a file
# ═══════════════════════════════════════════════════════════

def caesar_encrypt_file(input_path: str, shift: int) -> str:
    print(f"\n  Encrypting '{input_path}' with Caesar cipher (shift={shift})…")
    plain = read_file(input_path, "r")
    cipher = caesar_encrypt(plain, shift)
    out = build_output_path(input_path, "_caesar_encrypted")
    write_file(out, cipher, "w")
    return out


def caesar_decrypt_file(input_path: str, shift: int) -> str:
    print(f"\n  Decrypting '{input_path}' with Caesar cipher (shift={shift})…")
    cipher = read_file(input_path, "r")
    plain = caesar_decrypt(cipher, shift)
    out = build_output_path(input_path, "_caesar_decrypted")
    write_file(out, plain, "w")
    return out


# ═══════════════════════════════════════════════════════════
#  FERNET  –  encrypt / decrypt a file
# ═══════════════════════════════════════════════════════════

def fernet_encrypt_file(input_path: str, key_file: str = "secret.key") -> str:
    if not FERNET_AVAILABLE:
        print("  [!] 'cryptography' package not installed.")
        print("      Run:  pip install cryptography")
        sys.exit(1)
    print(f"\n  Encrypting '{input_path}' with Fernet (AES-128)…")
    key = generate_fernet_key(key_file)
    data = read_file(input_path, "rb")
    encrypted = fernet_encrypt(data, key)
    out = build_output_path(input_path, "_fernet_encrypted")
    write_file(out, encrypted, "wb")
    return out


def fernet_decrypt_file(input_path: str, key_file: str = "secret.key") -> str:
    if not FERNET_AVAILABLE:
        print("  [!] 'cryptography' package not installed.")
        print("      Run:  pip install cryptography")
        sys.exit(1)
    print(f"\n  Decrypting '{input_path}' with Fernet (AES-128)…")
    key = generate_fernet_key(key_file)
    data = read_file(input_path, "rb")
    try:
        decrypted = fernet_decrypt(data, key)
    except Exception:
        print("  [!] Decryption failed – wrong key or corrupted file.")
        sys.exit(1)
    out = build_output_path(input_path, "_fernet_decrypted")
    write_file(out, decrypted, "wb")
    return out


# ═══════════════════════════════════════════════════════════
#  INTERACTIVE MENU
# ═══════════════════════════════════════════════════════════

BANNER = """
╔══════════════════════════════════════════════════════╗
║        FILE ENCRYPTION / DECRYPTION TOOL             ║
║        Codveda Technologies  –  Python Intern        ║
║        Hagai John Mkawe  |  ID: CV/A1/69165          ║
╚══════════════════════════════════════════════════════╝
"""

MENU = """
  ┌─────────────────────────────────────────┐
  │  1. Caesar Cipher  –  Encrypt a file    │
  │  2. Caesar Cipher  –  Decrypt a file    │
  │  3. Fernet (AES)   –  Encrypt a file    │
  │  4. Fernet (AES)   –  Decrypt a file    │
  │  5. Exit                                │
  └─────────────────────────────────────────┘
"""


def get_file_path(prompt: str) -> str:
    while True:
        path = input(f"  {prompt}: ").strip().strip('"').strip("'")
        if not path:
            print("  [!] Path cannot be empty. Please try again.")
        elif os.path.isdir(path):
            print(f"  [!] That is a FOLDER, not a file: '{path}'")
            print("      Please enter a full path to a FILE, e.g.:")
            print("      D:\\SEM2 NOTES\\SIMULATION AND MODELLING\\notes.txt")
        elif not os.path.exists(path):
            print(f"  [!] File not found: '{path}'. Please check the path and try again.")
        else:
            return path


def get_shift() -> int:
    try:
        shift = int(input("  Enter Caesar shift (1-25) [default 3]: ").strip() or "3")
        return max(1, min(25, shift))
    except ValueError:
        print("  [!] Invalid shift – using default (3).")
        return 3


def main():
    print(BANNER)
    while True:
        print(MENU)
        choice = input("  Select an option (1-5): ").strip()

        if choice == "1":
            path = get_file_path("Enter path to the TEXT file to encrypt")
            shift = get_shift()
            caesar_encrypt_file(path, shift)

        elif choice == "2":
            path = get_file_path("Enter path to the encrypted TEXT file")
            shift = get_shift()
            caesar_decrypt_file(path, shift)

        elif choice == "3":
            path = get_file_path("Enter path to the file to encrypt (any type)")
            fernet_encrypt_file(path)

        elif choice == "4":
            path = get_file_path("Enter path to the Fernet-encrypted file")
            fernet_decrypt_file(path)

        elif choice == "5":
            print("\n  Goodbye! 👋\n")
            break

        else:
            print("  [!] Invalid choice – please enter 1 to 5.")


if __name__ == "__main__":
    main()