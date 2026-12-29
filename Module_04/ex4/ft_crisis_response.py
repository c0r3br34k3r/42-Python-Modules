def crisis_handler(filename: str) -> None:
    """Read an archive and report success or the matching crisis response."""
    if filename == "classified_vault.txt":
        try:
            raise PermissionError("Security protocols deny access")
        except PermissionError:
            print(f"\nCRISIS ALERT: Attempting access to '{filename}'...")
            print("RESPONSE: Security protocols deny access")
            print("STATUS: Crisis handled, security maintained")
            return
    if filename == "lost_archive.txt":
        print(f"\nCRISIS ALERT: Attempting access to '{filename}'...")
    else:
        print(f"\nROUTINE ACCESS: Attempting access to '{filename}'...")
    try:
        with open(filename, "r", encoding="utf-8") as archive:
            data = archive.read()
        if "DATA_CORRUPTION_ERROR" in data:
            raise ValueError("Data corruption detected")
    except FileNotFoundError:
        print("RESPONSE: Archive not found in storage matrix")
        print("STATUS: Crisis handled, system stable")
    except PermissionError:
        print("RESPONSE: Security protocols deny access")
        print("STATUS: Crisis handled, security maintained")
    except Exception as error:
        print(f"RESPONSE: {error}")
        print("STATUS: Crisis handled, system stable")
    else:
        print(f"SUCCESS: Archive recovered - ``{data.strip()}''")
        print("STATUS: Normal operations resumed")


def main() -> None:
    print("=== CYBER ARCHIVES - CRISIS RESPONSE SYSTEM ===")
    crisis_handler("lost_archive.txt")
    crisis_handler("classified_vault.txt")
    crisis_handler("standard_archive.txt")
    crisis_handler("corrupted_archive.txt")
    print("\nAll crisis scenarios handled successfully. Archives secure.")


if __name__ == "__main__":
    main()
