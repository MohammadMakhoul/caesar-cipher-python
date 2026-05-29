config: dict = {
    "encryption_key": 2,
    "caesar_key": 3,
    "app_name": "Text Encryption System",
    "version": "1.0"
}

SPECIAL_CHARS: set = {"!", "@", "#", "$", "%", "^", "&", "*"}

MODES: dict = {
    "1": "Text → Encrypted Text",
    "2": "Text → Binary",
    "3": "Caesar Cipher",
    "4": "Decrypt Text",
    "5": "History",
    "6": "Exit"
}

history: list = []


def encrypt_text(text: str, key: int = config["encryption_key"]) -> str:

    encrypted_chars = list(map(lambda ch: chr(ord(ch) + key), text))
    return "".join(encrypted_chars)


def decrypt_text(text: str, key: int = config["encryption_key"]) -> str:

    decrypted_chars = list(map(lambda ch: chr(ord(ch) - key), text))
    return "".join(decrypted_chars)


def char_to_binary(ch: str) -> str:

    return format(ord(ch), "08b")


def text_to_binary(text: str) -> str:

    encrypted = encrypt_text(text)
    binary_parts = list(map(char_to_binary, encrypted))
    return "   ".join(binary_parts)


def caesar_cipher(text: str, shift: int = config["caesar_key"]) -> str:
    result = []
    for ch in text:
        if ch.isalpha():
            base = ord('A') if ch.isupper() else ord('a')
            result.append(chr((ord(ch) - base + shift) % 26 + base))
        else:
            result.append(ch)
    return "".join(result)


def caesar_decrypt(text: str, shift: int = config["caesar_key"]) -> str:

    return caesar_cipher(text, -shift)



def analyze_text(original: str, encrypted: str) -> dict:
    letters_only = list(filter(str.isalpha, original))

    digits_only = list(filter(str.isdigit, original))

    unique_chars: set = set(original)

    char_map = {}
    for i, (orig_ch, enc_ch) in enumerate(zip(original, encrypted)):
        char_map[i] = {"original": orig_ch, "encrypted": enc_ch}

    stats: dict = {
        "length": len(original),
        "letters": len(letters_only),
        "digits": len(digits_only),
        "unique_chars": len(unique_chars),
        "special_chars_found": len(unique_chars & SPECIAL_CHARS),  # Set intersection
        "char_map": char_map
    }
    return stats


def filter_printable(text: str) -> str:
    return "".join(filter(lambda ch: ch.isprintable(), text))


def add_to_history(operation: str, original: str, result: str) -> None:
    entry: dict = {
        "id": len(history) + 1,
        "operation": operation,
        "original": original[:30] + "..." if len(original) > 30 else original,
        "result": result[:30] + "..." if len(result) > 30 else result
    }
    history.append(entry)


def show_history() -> None:
    if not history:
        print("\n  [ No history yet ]\n")
        return

    print("\n" + "═" * 55)
    print("  📋  OPERATION HISTORY")
    print("═" * 55)

    for index, entry in enumerate(history, start=1):
        print(f"  [{index}] {entry['operation']}")
        print(f"       Original : {entry['original']}")
        print(f"       Result   : {entry['result']}")
        print("  " + "─" * 51)


def display_menu() -> None:
    print("\n" + "═" * 55)
    print(f"   🔐  {config['app_name']}  v{config['version']}")
    print("═" * 55)

    for key, value in MODES.items():
        icon = "🚪" if key == "6" else "📜" if key == "5" else "🔑"
        print(f"   {icon}  [{key}]  {value}")

    print("═" * 55)


def display_analysis(stats: dict) -> None:

    print("\n  📊 Text Analysis:")
    print(f"     • Total length    : {stats['length']}")
    print(f"     • Letters         : {stats['letters']}")
    print(f"     • Digits          : {stats['digits']}")
    print(f"     • Unique chars    : {stats['unique_chars']}")
    print(f"     • Special chars   : {stats['special_chars_found']}")


to_upper       = lambda text: text.upper()
to_lower       = lambda text: text.lower()
reverse_text   = lambda text: text[::-1]
count_spaces   = lambda text: text.count(" ")
is_empty       = lambda text: len(text.strip()) == 0

text_operations: dict = {
    "upper"  : to_upper,
    "lower"  : to_lower,
    "reverse": reverse_text,
    "spaces" : count_spaces,
}



def main() -> None:

    print("\n  Welcome to the Text Encryption System!")


    while True:
        display_menu()

        choice: str = input("  Enter your choice: ").strip()

        if choice == "1":
            text: str = input("\n  Enter text to encrypt: ")

            if is_empty(text):
                print("  ⚠️  No text entered!")
                continue

            encrypted: str = encrypt_text(text)
            clean_encrypted: str = filter_printable(encrypted)
            stats: dict = analyze_text(text, encrypted)

            print(f"\n  ✅  Original  : {text}")
            print(f"  🔒  Encrypted : {clean_encrypted}")
            display_analysis(stats)

            add_to_history("Encrypt (ASCII Shift)", text, clean_encrypted)

        elif choice == "2":
            text = input("\n  Enter text to convert to Binary: ")

            if is_empty(text):
                print("  ⚠️  No text entered!")
                continue

            binary: str = text_to_binary(text)
            print(f"\n  ✅  Original : {text}")
            print(f"  💻  Binary  :\n  {binary}")

            add_to_history("Text → Binary", text, binary[:40])

        elif choice == "3":
            text = input("\n  Enter text for Caesar cipher: ")

            if is_empty(text):
                print("  ⚠️  No text entered!")
                continue

            print("\n  Caesar Cipher results with different keys:")
            print("  " + "─" * 45)

            for shift in range(1, 6):
                result: str = caesar_cipher(text, shift)
                print(f"  Key {shift}: {result}")

            final: str = caesar_cipher(text)
            print(f"\n  ✅  Default (key={config['caesar_key']}): {final}")

            add_to_history("Caesar Cipher", text, final)

        elif choice == "4":
            text = input("\n  Enter encrypted text to decrypt: ")

            if is_empty(text):
                print("  ⚠️  No text entered!")
                continue

            decrypted: str = decrypt_text(text)
            print(f"\n  🔓  Decrypted: {decrypted}")

            add_to_history("Decrypt", text, decrypted)

        elif choice == "5":
            show_history()

        elif choice == "6":
            print("\n  👋  Goodbye!\n")
            break

        else:
            print("  ❌  Invalid choice! Please enter 1-6.")

        input("\n  Press Enter to continue...")



if __name__ == "__main__":
    main()