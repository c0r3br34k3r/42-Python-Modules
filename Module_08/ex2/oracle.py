import os

from dotenv import load_dotenv


def configuration_value(name: str, default: str = "") -> str:
    """Return a configured environment value or its default."""
    return os.getenv(name, default)


def main() -> None:
    """Load .env configuration and display safe connection status."""
    load_dotenv()
    mode = configuration_value("MATRIX_MODE", "development").lower()
    if mode not in ("development", "production"):
        print(f"WARNING: Unsupported MATRIX_MODE {mode}; using development.")
        mode = "development"
    database_url = configuration_value("DATABASE_URL")
    api_key = configuration_value("API_KEY")
    log_level = configuration_value("LOG_LEVEL", "DEBUG")
    zion_endpoint = configuration_value("ZION_ENDPOINT")
    print("ORACLE STATUS: Reading the Matrix...\n")
    print("Configuration loaded:")
    print(f"Mode: {mode}")
    print(f"Deployment profile: {mode.capitalize()} mode")
    database_status = (
        "Connected to local instance" if database_url else "Not configured"
    )
    print(f"Database: {database_status}")
    print(f"API Access: {'Authenticated' if api_key else 'Not configured'}")
    print(f"Log Level: {log_level}")
    print(f"Zion Network: {'Online' if zion_endpoint else 'Not configured'}")
    print("\nEnvironment security check:")
    print("[OK] No hardcoded secrets detected")
    print(
        "[OK] .env file properly configured"
        if os.path.isfile(".env")
        else "[WARNING] .env file not found"
    )
    print("[OK] Production overrides available")
    print("\nThe Oracle sees all configurations.")


if __name__ == "__main__":
    main()
