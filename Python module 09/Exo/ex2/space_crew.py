from enum import Enum
from pydantic import BaseModel, Field, ValidationError, model_validator
from datetime import datetime
from typing import Any


class CrewRank(Enum):
    CADET = "cadet"
    OFFICER = "officer"
    LIEUTENANT = "lieutenant"
    CAPTAIN = "captain"
    COMMANDER = "commander"


class CrewMember(BaseModel):
    member_id: str = Field(min_length=3, max_length=10)
    name: str = Field(min_length=2, max_length=50)
    rank: CrewRank
    age: int = Field(ge=18, le=80)
    specialization: str = Field(min_length=3, max_length=30)
    years_experience: int = Field(ge=0, le=50)
    is_active: bool = True


class SpaceMission(BaseModel):
    mission_id: str = Field(min_length=5, max_length=15)
    mission_name: str = Field(min_length=3, max_length=100)
    destination: str = Field(min_length=3, max_length=50)
    launch_date: datetime
    duration_days: int = Field(ge=1, le=3650)
    crew: list[CrewMember] = Field(min_length=1, max_length=12)
    mission_status: str = "planned"
    budget_millions: float = Field(ge=1.0, le=10000.0)

    @model_validator(mode='after')
    def mission_validation_rules(self) -> "SpaceMission":
        if not self.mission_id.startswith("M"):
            raise ValueError("Mission ID must start with 'M'")

        has_leader = False
        for member in self.crew:
            if (
                member.rank == CrewRank.CAPTAIN
                or member.rank == CrewRank.COMMANDER
            ):
                has_leader = True
        if not has_leader:
            raise ValueError("Mission must have at least one Commander or "
                             "Captain")

        if self.duration_days > 365:
            experienced = 0
            for member in self.crew:
                if member.years_experience >= 5:
                    experienced += 1
            if experienced < len(self.crew) / 2:
                raise ValueError("Long missions (> 365 days) need 50% "
                                 "experienced crew (5+ years)")

        for member in self.crew:
            if not member.is_active:
                raise ValueError("All crew members must be active")

        return self


def show_mission_validation(space_mission: SpaceMission) -> None:
    print("Valid mission created:")
    print(f"Mission: {space_mission.mission_name}")
    print(f"ID: {space_mission.mission_id}")
    print(f"Destination: {space_mission.destination}")
    print(f"Duration: {space_mission.duration_days} days")
    print(f"Budget: ${space_mission.budget_millions}M")
    print(f"Crew size: {len(space_mission.crew)}")
    print("Crew members:")
    for member in space_mission.crew:
        print(f"- {member.name} ({member.rank.value}) - "
              f"{member.specialization}")


def main() -> None:
    mission1: dict[str, Any] = {
        "mission_id": "M2024_MARS",
        "mission_name": "Mars Colony Establishment",
        "destination": "Mars",
        "launch_date": "2026-01-01",
        "duration_days": "900",
        "budget_millions": "2500.0",
        "crew": [
            {
                "member_id": "C01",
                "name": "Sarah Connor",
                "rank": "commander",
                "age": "40",
                "specialization": "Mission Command",
                "years_experience": "20",
            },
            {
                "member_id": "C02",
                "name": "John Smith",
                "rank": "lieutenant",
                "age": "30",
                "specialization": "Navigation",
                "years_experience": "8",
            },
            {
                "member_id": "C03",
                "name": "Alice Johnson",
                "rank": "officer",
                "age": "25",
                "specialization": "Engineering",
                "years_experience": "4",
            },
        ],
    }
    space_mission1 = SpaceMission(**mission1)

    mission2: dict[str, Any] = {
        "mission_id": "M2024_MARS",
        "mission_name": "Mars Colony Establishment",
        "destination": "Mars",
        "launch_date": "2026-01-01",
        "duration_days": "900",
        "budget_millions": "2500.0",
        "crew": [
            {
                "member_id": "C01",
                "name": "Sarah Connor",
                "rank": "lieutenant",
                "age": "40",
                "specialization": "Mission Command",
                "years_experience": "20",
            },
            {
                "member_id": "C02",
                "name": "John Smith",
                "rank": "officer",
                "age": "30",
                "specialization": "Navigation",
                "years_experience": "8",
            },
            {
                "member_id": "C03",
                "name": "Alice Johnson",
                "rank": "cadet",
                "age": "25",
                "specialization": "Engineering",
                "years_experience": "4",
            },
        ],
    }

    print("Space Mission Crew Validation")
    print("=========================================")
    show_mission_validation(space_mission1)
    print("\n=========================================")

    try:
        space_mission2 = SpaceMission(**mission2)
        show_mission_validation(space_mission2)
    except ValidationError as e:
        error = e.errors()
        message = error[0]["msg"].replace("Value error, ", "")
        print("Expected validation error:")
        print(message)


if __name__ == "__main__":
    main()
