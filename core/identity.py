from pathlib import Path
from typing import Any
import json 

path = Path(__file__).parent.parent / "data" / "identity.json"

def load_identity() -> dict[str,Any]:
    with open(path,"r",encoding="utf-8") as f:
        identity = json.load(f)
    
    return identity