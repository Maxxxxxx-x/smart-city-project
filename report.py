from dataclasses import dataclass, asdict
from typing import Tuple

import base64
import json


@dataclass
class Report:
    client_id: str
    coordinate: Tuple[float, float]
    description: str
    image: bytes

    def __post_init__(self):
        if not isinstance(self.coordinate, (list, tuple)) or  len(self.coordinate) != 2:
            raise ValueError(
                "Coordinate must be a tuple of exactly 2 floats. [lon, lat]")

    def __str__(self) -> str:
        return (
            f"Client Id: {self.client_id}\n"
            f"Coordinates: {self.coordinate}\n"
            f"Description: {self.description}\n"
            f"Image Size: {len(self.image)} bytes"
        )

    def to_json(self) -> str:
        data = asdict(self)
        data["image"] = base64.b64encode(self.image).decode("utf-8")
        return json.dumps(data)

    @classmethod
    def from_json(cls, json_str: str):
        data = json.loads(json_str)
        data["image"] = base64.b64decode(data["image"])
        data["coordinate"] = tuple(data["coordinate"])
        return cls(**data)
