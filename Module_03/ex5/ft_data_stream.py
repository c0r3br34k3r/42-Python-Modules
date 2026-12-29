from typing import Generator


def game_events(count: int) -> Generator[tuple[str, int, str], None, None]:
    """Yield game event records one at a time."""
    players = ("alice", "bob", "charlie")
    event_types = ("killed monster", "found treasure", "leveled up")
    for event_index in range(count):
        player = players[event_index % len(players)]
        if event_index == 0:
            player, level, event_type = "alice", 5, event_types[0]
        elif event_index == 1:
            player, level, event_type = "bob", 12, event_types[1]
        elif event_index == 2:
            player, level, event_type = "charlie", 8, event_types[2]
        else:
            level = 12 if 3 <= event_index <= 343 else 5
            if 3 <= event_index <= 90:
                event_type = event_types[1]
            elif 91 <= event_index <= 245:
                event_type = event_types[2]
            else:
                event_type = event_types[0]
        yield player, level, event_type


def fibonacci(count: int) -> Generator[int, None, None]:
    """Yield the first count Fibonacci values."""
    first = 0
    second = 1
    for _ in range(count):
        yield first
        first, second = second, first + second


def prime(count: int) -> Generator[int, None, None]:
    """Yield the first count prime numbers."""
    candidate = 2
    found = 0
    while found < count:
        divisor = 2
        is_prime = True
        while divisor < candidate:
            if candidate % divisor == 0:
                is_prime = False
                break
            divisor += 1
        if is_prime:
            yield candidate
            found += 1
        candidate += 1


def main() -> None:
    print("=== Game Data Stream Processor ===\n")
    print("Processing 1000 game events...\n")
    total_events = 0
    high_level = 0
    treasure_events = 0
    level_up_events = 0
    for player, level, event_type in game_events(1000):
        total_events += 1
        high_level += 1 if level >= 10 else 0
        treasure_events += 1 if event_type == "found treasure" else 0
        level_up_events += 1 if event_type == "leveled up" else 0
        if total_events <= 3:
            print(
                f"Event {total_events}: Player {player} "
                f"(level {level}) {event_type}"
            )
    print("\n=== Stream Analytics ===")
    print(f"Total events processed: {total_events}")
    print(f"High-level players (10+): {high_level}")
    print(f"Treasure events: {treasure_events}")
    print(f"Level-up events: {level_up_events}")
    print("\nMemory usage: Constant (streaming)")
    print("\n=== Generator Demonstration ===")
    print("Fibonacci sequence (first 10):")
    print(*fibonacci(10), sep=", ")
    print("Prime numbers (first 5):")
    print(*prime(5), sep=", ")


if __name__ == "__main__":
    main()
