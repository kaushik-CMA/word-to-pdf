
import json
from pathlib import Path

from services import merge


# Application paths
BASE_DIR = Path(__file__).resolve().parent
CONFIG_FILE = BASE_DIR / "config" / "settings.json"


# Available services
SERVICES = {
    "merge": merge
}


def load_config() -> dict:
    """Load application configuration."""

    with CONFIG_FILE.open("r", encoding="utf-8") as file:
        return json.load(file)


def main() -> None:
    """Application entry point."""

    # Load configuration
    config = load_config()

    # Resolve directories relative to project root
    input_dir = BASE_DIR / config["input_directory"]
    output_dir = BASE_DIR / config["output_directory"]

    input_dir.mkdir(parents=True, exist_ok=True)
    output_dir.mkdir(parents=True, exist_ok=True)

    # Identify active service
    service_name = config["active_service"]

    if service_name not in SERVICES:
        raise ValueError(
            f"Unknown service: {service_name}"
        )

    # Get service configuration
    service_settings = config["services"].get(
        service_name, {}
    )

    if not service_settings.get("enabled", False):
        print(f"Service '{service_name}' is disabled.")
        return

    # Execute service
    print(f"Active service: {service_name}")
    print("-" * 35)

    service = SERVICES[service_name]

    service.process(
        input_dir,
        output_dir,
        service_settings
    )


if __name__ == "__main__":
    main()
