
import json
from pathlib import Path

from services import merge, word_to_pdf


BASE_DIR = Path(__file__).resolve().parent
CONFIG_FILE = BASE_DIR / "config" / "settings.json"


# Service registry
SERVICES = {
    "word_to_pdf": word_to_pdf,
    "merge": merge
}


def load_config() -> dict:
    with CONFIG_FILE.open("r", encoding="utf-8") as file:
        return json.load(file)


def main() -> None:

    config = load_config()

    input_dir = BASE_DIR / config["input_directory"]
    output_dir = BASE_DIR / config["output_directory"]

    input_dir.mkdir(parents=True, exist_ok=True)
    output_dir.mkdir(parents=True, exist_ok=True)

    service_name = config["active_service"]

    if service_name not in SERVICES:
        raise ValueError(f"Unknown service: {service_name}")

    service_settings = config["services"].get(
        service_name, {}
    )

    if not service_settings.get("enabled", False):
        print(f"Service '{service_name}' is disabled.")
        return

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
