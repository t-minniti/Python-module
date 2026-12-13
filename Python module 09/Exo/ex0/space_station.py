from pydantic import BaseModel, Field, ValidationError
from datetime import datetime
from typing import Any


class SpaceStation(BaseModel):
    station_id: str = Field(min_length=3, max_length=10)
    name: str = Field(min_length=1, max_length=50)
    crew_size: int = Field(ge=1, le=20)
    power_level: float = Field(ge=0.0, le=100.0)
    oxygen_level: float = Field(ge=0.0, le=100.0)
    last_maintenance: datetime
    is_operational: bool = True
    notes: str | None = Field(default=None, max_length=200)


def show_station_data(station: SpaceStation) -> None:
    print(f"ID: {station.station_id}")
    print(f"Name: {station.name}")
    print(f"Crew: {station.crew_size} people")
    print(f"Power: {station.power_level}%")
    print(f"Oxygen: {station.oxygen_level}%")
    if station.is_operational:
        print("Status: Operational")
    else:
        print("Status: Not operational")


def main() -> None:
    SpaceStation1: dict[str, Any] = {
        "station_id": "ISS001",
        "name": "International Space Station",
        "crew_size": 6,
        "power_level": 85.5,
        "oxygen_level": 92.3,
        "last_maintenance": datetime.now(),
        "is_operational": True
    }
    station = SpaceStation(**SpaceStation1)

    SpaceStation2: dict[str, Any] = {
        "station_id": "ISS001",
        "name": "International Space Station",
        "crew_size": 25,
        "power_level": 85.5,
        "oxygen_level": 92.3,
        "last_maintenance": datetime.now(),
        "is_operational": True
    }

    print("Space Station Data Validation")
    print("========================================")
    print("Valid station created:")
    show_station_data(station)
    print("\n========================================")
    try:
        station2 = SpaceStation(**SpaceStation2)
        show_station_data(station2)
    except ValidationError as e:
        error = e.errors()
        message = error[0]["msg"]
        print("Expected validation error:")
        print(message)


if __name__ == "__main__":
    main()
