import alchemy
import alchemy.elements


def main() -> None:
    print("=== Sacred Scroll Mastery ===\n")
    print("Testing direct module access:")
    print(f"alchemy.elements.create_fire(): {alchemy.elements.create_fire()}")
    water_result = alchemy.elements.create_water()
    print(f"alchemy.elements.create_water(): {water_result}")
    earth_result = alchemy.elements.create_earth()
    print(f"alchemy.elements.create_earth(): {earth_result}")
    print(f"alchemy.elements.create_air(): {alchemy.elements.create_air()}")
    print("\nTesting package-level access (controlled by __init__.py):")
    print(f"alchemy.create_fire(): {alchemy.create_fire()}")
    print(f"alchemy.create_water(): {alchemy.create_water()}")
    for name in ("create_earth", "create_air"):
        try:
            getattr(alchemy, name)()
        except AttributeError:
            print(f"alchemy.{name}(): AttributeError - not exposed")
    print("\nPackage metadata:")
    print(f"Version: {alchemy.__version__}")
    print(f"Author: {alchemy.__author__}")


if __name__ == "__main__":
    main()
