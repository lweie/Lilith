from pathlib import Path
from typing import Any
from datetime import datetime
import json


state_path = Path(__file__).parent.parent / "data" / "state.json"


# =========================
# state_IO
# =========================

def load_state() -> dict[str, Any]:
    with open(state_path, "r", encoding="utf-8") as state:
        return json.load(state)


def save_state(state: dict[str, Any]) -> None:
    with open(state_path, "w", encoding="utf-8") as file:
        json.dump(state, file, ensure_ascii=False, indent=4)


# =========================
# state_get
# =========================

def get_state() -> dict[str, Any]:
    return load_state()


def get_emotion() -> dict[str, Any]:
    return load_state()["emotion"]


def get_energy() -> dict[str, Any]:
    return load_state()["energy"]


def get_activity() -> dict[str, Any]:
    return load_state()["presence"]


def get_continuity() -> dict[str, Any]:
    return load_state()["continuity"]


def get_ritual() -> dict[str, Any]:
    return load_state()["ritual"]


# =========================
# state_update
# =========================

def update_emotion(emotion: dict[str, Any]) -> None:
    state = load_state()
    state["emotion"] = emotion
    save_state(state)


def update_energy(energy: str) -> None:
    state = load_state()

    if energy not in ["high", "normal", "low"]:
        raise ValueError(f"Invalid energy level: {energy}")

    state["energy"]["level"] = energy
    save_state(state)


def update_presence(status: str, activity: str) -> None:
    state = load_state()

    if status not in ["active", "idle", "sleeping"]:
        raise ValueError(f"Invalid presence status: {status}")

    if activity not in [
        "waiting",
        "daydreaming",
        "reading",
        "listening_music",
        
        "standing",
        "walking",
        "talking",
        "thinking",
        "watching_user",
        
            
        "sleeping",
        "dreaming"
    ]:
        raise ValueError(f"Invalid activity: {activity}")

    state["presence"]["status"] = status
    state["presence"]["activity"] = activity

    save_state(state)


def update_continuity(event: bool) -> None:
    state = load_state()
    continuity = state["continuity"]

    today = datetime.now().strftime("%Y-%m-%d")

    if event and continuity["last_open_date"] != today:
        continuity["companion_days"] += 1
        continuity["last_open_date"] = today

    state["continuity"] = continuity
    save_state(state)


def update_ritual(daily_done: bool) -> None:
    state = load_state()
    state["ritual"]["daily_done"] = daily_done
    save_state(state)