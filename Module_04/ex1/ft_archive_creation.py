def main() -> None:
    filename = "new_discovery.txt"
    entries = [
        "[ENTRY 001] New quantum algorithm discovered\n",
        "[ENTRY 002] Efficiency increased by 347%\n",
        "[ENTRY 003] Archived by Data Archivist trainee\n",
    ]
    print("=== CYBER ARCHIVES - PRESERVATION SYSTEM ===\n")
    print(f"Initializing new storage unit: {filename}")
    archive = open(filename, "w", encoding="utf-8")
    try:
        print("Storage unit created successfully...\n")
        print("Inscribing preservation data...")
        for entry in entries:
            print(entry, end="")
            archive.write(entry)
    finally:
        archive.close()
    print("\nData inscription complete. Storage unit sealed.")
    print(f"Archive '{filename}' ready for long-term preservation.")


if __name__ == "__main__":
    main()
