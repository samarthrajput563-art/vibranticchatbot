import os
import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
AGENTS_FILE = BASE_DIR / "database" / "agents.json"


def load_agents():

    if not os.path.exists(AGENTS_FILE):
        return []

    with open(
        AGENTS_FILE,
        "r",
        encoding="utf-8"
    ) as f:

        return json.load(f)


def save_agent(agent):

    agents = load_agents()

    agents.append(agent)

    with open(
        AGENTS_FILE,
        "w",
        encoding="utf-8"
    ) as f:

        json.dump(
            agents,
            f,
            indent=4
        )


def get_agents():

    return load_agents()