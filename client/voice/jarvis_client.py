import os
import sys

import httpx
from dotenv import load_dotenv


def main() -> None:
    load_dotenv()
    command = " ".join(sys.argv[1:]).strip()
    if not command:
        command = input("Jarvis> ").strip()

    api_url = os.getenv("JARVIS_API_URL", "http://localhost:8000").rstrip("/")
    api_key = os.getenv("JARVIS_API_KEY", "")
    headers = {"X-API-Key": api_key} if api_key else {}

    response = httpx.post(
        f"{api_url}/commands",
        json={"command": command, "source": "notebook"},
        headers=headers,
        timeout=30,
    )
    response.raise_for_status()
    print(response.json()["message"])


if __name__ == "__main__":
    main()
