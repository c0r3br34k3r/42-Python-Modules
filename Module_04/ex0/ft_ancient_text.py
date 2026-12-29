def main() -> None:
    filename = "ancient_fragment.txt"
    print("=== CYBER ARCHIVES - DATA RECOVERY SYSTEM ===\n")
    print(f"Accessing Storage Vault: {filename}")
    try:
        archive = open(filename, "r", encoding="utf-8")
    except FileNotFoundError:
        print("ERROR: Storage vault not found. Run data generator first.")
        return
    try:
        data = archive.read()
    finally:
        archive.close()
    print("Connection established...\n")
    print("RECOVERED DATA:")
    print(data, end="")
    print("\nData recovery complete. Storage unit disconnected.")


if __name__ == "__main__":
    main()
