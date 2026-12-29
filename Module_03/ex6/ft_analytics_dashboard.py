def main() -> None:
    scores = {"alice": 2300, "bob": 1800, "charlie": 2150, "diana": 2050}
    achievements = {
        "alice": {"first_kill", "level_10", "collector"},
        "bob": {"first_kill", "level_10"},
        "charlie": {"level_10", "boss_slayer", "collector"},
        "diana": {"first_kill", "speed_demon"},
    }
    regions = {
        "alice": "north",
        "bob": "east",
        "charlie": "north",
        "diana": "central",
    }
    high_scorers = [name for name, score in scores.items() if score > 2000]
    doubled_scores = [score * 2 for score in scores.values()]
    active_players = [name for name in scores if achievements[name]]
    score_categories = {
        "high": len([score for score in scores.values() if score > 2000]),
        "medium": len(
            [score for score in scores.values() if 1500 <= score <= 2000]
        ),
        "low": len([score for score in scores.values() if score < 1500]),
    }
    achievement_counts = {
        name: len(player_achievements)
        for name, player_achievements in achievements.items()
    }
    unique_players = {name for name in scores}
    unique_achievements = {
        achievement
        for player_achievements in achievements.values()
        for achievement in player_achievements
    }
    active_regions = {regions[name] for name in active_players}
    total_score = sum(scores.values())
    top_performer = max(scores, key=lambda name: scores[name])
    print("=== Game Analytics Dashboard ===")
    print("\n=== List Comprehension Examples ===")
    print(f"High scorers (>2000): {high_scorers}")
    print(f"Scores doubled: {doubled_scores}")
    print(f"Active players: {active_players}")
    print("\n=== Dict Comprehension Examples ===")
    print(f"Player scores: {scores}")
    print(f"Score categories: {score_categories}")
    print(f"Achievement counts: {achievement_counts}")
    print("\n=== Set Comprehension Examples ===")
    print(f"Unique players: {unique_players}")
    print(f"Unique achievements: {unique_achievements}")
    print(f"Active regions: {active_regions}")
    print("\n=== Combined Analysis ===")
    print(f"Total players: {len(scores)}")
    print(f"Total unique achievements: {len(unique_achievements)}")
    print(f"Average score: {total_score / len(scores)}")
    print(
        f"Top performer: {top_performer} ({scores[top_performer]} points, "
        f"{achievement_counts[top_performer]} achievements)"
    )


if __name__ == "__main__":
    main()
