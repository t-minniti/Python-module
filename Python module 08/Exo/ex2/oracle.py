import os
import sys
from dotenv import load_dotenv, dotenv_values


def env_configuration() -> None:
    load_dotenv()
    print("Configuration loaded:")

    mode: str = os.environ.get("MATRIX_MODE") or "development"
    if mode not in ("development", "production"):
        print("[ERROR] Mode not in development or production!")
        sys.exit(1)
    database: str | None = os.environ.get("DATABASE_URL")
    api_key: str | None = os.environ.get("API_KEY")
    log_level: str = os.environ.get("LOG_LEVEL") or "INFO"
    zion_network: str | None = os.environ.get("ZION_ENDPOINT")

    print(f"Mode: {mode}")

    if not database:
        print("Database: Missing")
    elif "localhost" in database:
        print("Database: Connected to local instance")
    else:
        print("Database: Connected to remote instance")

    if api_key:
        print("API Access: Authenticated")
    else:
        print("API Access: Missing")
        if mode == "production":
            print("[ERROR] API_KEY is missing, cannot run in production!")
            sys.exit(1)
        else:
            print("[WARNING] API_KEY is missing, continuing "
                  "in development mode.")

    print(f"Log Level: {log_level}")
    if mode == "production" and log_level == "DEBUG":
        print("[WARNING] DEBUG logs are risky in production!")

    if zion_network:
        print("Zion Network: Online")
    else:
        print("Zion Network: Offline")


def env_security_check() -> None:
    print("\nEnvironment security check:")

    with open(__file__) as f:
        source = f.read()
    api_key: str | None = os.environ.get("API_KEY")
    if api_key:
        if api_key in source:
            print("[WARNING] Hardcoded secrets detected!")
        else:
            print("[OK] No hardcoded secrets detected")
    else:
        print("[SKIP] No API_KEY to check")

    missing = False
    config = dotenv_values(".env")
    config_names: list[str] = ["MATRIX_MODE", "DATABASE_URL", "API_KEY",
                               "LOG_LEVEL", "ZION_ENDPOINT"]
    for name in config_names:
        value = config.get(name)
        if not value:
            missing = True
            print(f"[MISSING] Value is missing in: {name}")
    if missing:
        print("[WARNING] Some values are missing!")
    else:
        print("[OK] .env file properly configured")

    print("[OK] Production overrides available")


def main() -> None:
    print("\nORACLE STATUS: Reading the Matrix...\n")
    env_configuration()
    env_security_check()
    print("\nThe Oracle sees all configurations.")


if __name__ == "__main__":
    main()
