def main() -> None:
    alice = {"first_kill", "level_10", "treasure_hunter", "speed_demon"}
    bob = {"first_kill", "level_10", "boss_slayer", "collector"}
    charlie = {
        "level_10",
        "treasure_hunter",
        "boss_slayer",
        "speed_demon",
        "perfectionist",
    }
    print("=== Achievement Tracker System ===\n")
    print(f"Player alice achievements: {alice}")
    print(f"Player bob achievements: {bob}")
    print(f"Player charlie achievements: {charlie}")
    all_achievements = alice.union(bob, charlie)
    common_to_all = alice.intersection(bob, charlie)
    rare = (alice.union(bob).union(charlie)).difference(
        alice.intersection(bob).union(alice.intersection(charlie)).union(
            bob.intersection(charlie)
        )
    )
    print("\n=== Achievement Analytics ===")
    print(f"All unique achievements: {all_achievements}")
    print(f"Total unique achievements: {len(all_achievements)}")
    print(f"Common to all players: {common_to_all}")
    print(f"Rare achievements (1 player): {rare}")
    print(f"Alice vs Bob common: {alice.intersection(bob)}")
    print(f"Alice unique: {alice.difference(bob)}")
    print(f"Bob unique: {bob.difference(alice)}")


if __name__ == "__main__":
    main()
