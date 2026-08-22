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

def update_va(valence: float, arousal: float) -> None:
    state = load_state()

    new_valence = state["emotion"]["base"]["valence"] + valence
    new_arousal = state["emotion"]["base"]["arousal"] + arousal

    validate_va(new_valence,new_arousal)

    state["emotion"]["base"]["valence"] = new_valence
    state["emotion"]["base"]["arousal"] = new_arousal

    save_state(state)



def update_base_mood(mood: str) -> None:
    state = load_state()

    validate_base_mood(mood)

    state["emotion"]["base"]["label"] = mood

    save_state(state)



def update_temporary_mood(mood: str) -> None:
    state = load_state()

    validate_temporary_mood(mood)

    state["emotion"]["temporary"]["label"] = mood

    save_state(state)



def update_intensity(intensity: float) -> None:
    state = load_state()

    new_intensity = state["emotion"]["temporary"]["intensity"] + intensity

    validate_intensity(new_intensity)

    state["emotion"]["temporary"]["intensity"] = new_intensity

    save_state(state)
    
    
def update_duration(duration:int) -> None:
    state = load_state()

    new_duration = state["emotion"]["temporary"]["duration"] + duration

    validate_duration(new_duration)

    state["emotion"]["temporary"]["duration"] = new_duration

    save_state(state)
    
    
def update_start_time() -> None:
    state = load_state()

    start_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    validate_start_time(start_time)

    state["emotion"]["temporary"]["start_time"] = start_time

    save_state(state)



def update_cognitive(cognitive: str) -> None:
    state = load_state()

    validate_cognitive(cognitive)

    state["emotion"]["cognitive"]["label"] = cognitive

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


# =========================
# emotion_engine
# =========================

BASE_MOODS: dict[str, list[str]] = {
    "calm": [
        "calm",
        "peaceful",
        "comfortable",
        "relaxed"
    ],
    
    "happy": [
        "happy"
    ],

    "affectionate": [
        "affection",
        "cherish"
    ],

    "sad": [
        "sad",
        "lonely"
    ]
}


TEMPORARY_MOODS: dict[str, list[str]] = {
    
    "positive_reaction": [
        "delighted",
        "excited",
        "touched"
    ],

    "social_reaction": [
        "shy",
        "surprised",
        "missing"
    ],

    "negative_reaction": [
        "disappointed",
        "hurt",
        "afraid",
        "anxious",
        "worried"
    ]
}


COGNITIVE_STATES: dict[str, list[str]] = {
    "cognitive": [
        "curious",
        "confused",
        "thoughtful",
        "regretful",
        "null"
    ]
}


def validate_va(valence: float, arousal: float) -> bool:

    if valence < -1 or valence > 1:
        raise ValueError(f"Invalid valence: {valence}")

    if arousal < -1 or arousal > 1:
        raise ValueError(f"Invalid arousal: {arousal}")

    return True


def validate_base_mood(mood: str) -> bool:

    for emotions in BASE_MOODS.values():
        if mood in emotions:
            return True

    raise ValueError(f"Invalid base mood: {mood}")


def validate_temporary_mood(mood: str) -> bool:

    for emotions in TEMPORARY_MOODS.values():
        if mood in emotions:
            return True

    raise ValueError(f"Invalid temporary mood: {mood}")


def validate_intensity(intensity: float) -> bool:

    if intensity < 0 or intensity > 1:
        raise ValueError(f"Invalid intensity: {intensity}")

    return True


def validate_duration(duration: int) -> bool:

    if duration <= 0 or duration > 600:
        raise ValueError(f"Invalid duration: {duration}")

    return True


def validate_cognitive(cognitive: str) -> bool:

    for states in COGNITIVE_STATES.values():
        if cognitive in states:
            return True

    raise ValueError(f"Invalid cognitive state: {cognitive}")


def validate_start_time(start_time: str) -> bool:

    try:
        datetime.strptime(start_time, "%Y-%m-%d %H:%M:%S")
        return True

    except ValueError:
        raise ValueError(f"Invalid start time: {start_time}")


def clear_temporary_mood() -> None:
    state = load_state()

    state["emotion"]["temporary"]["label"] = None
    state["emotion"]["temporary"]["intensity"] = 0
    state["emotion"]["temporary"]["duration"] = 0
    state["emotion"]["temporary"]["start_time"] = None

    save_state(state)