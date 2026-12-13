from pydantic import Field, BaseModel, model_validator, ValidationError
from enum import Enum
from datetime import datetime
from typing import Any


class ContactType(Enum):
    RADIO = "radio"
    VISUAL = "visual"
    PHYSICAL = "physical"
    TELEPATHIC = "telepathic"


class AlienContact(BaseModel):
    contact_id: str = Field(min_length=5, max_length=15)
    timestamp: datetime
    location: str = Field(min_length=3, max_length=100)
    contact_type: ContactType
    signal_strength: float = Field(ge=0.0, le=10.0)
    duration_minutes: int = Field(ge=1, le=1440)
    witness_count: int = Field(ge=1, le=100)
    message_received: str | None = Field(default=None, max_length=500)
    is_verified: bool = False

    @model_validator(mode='after')
    def check_business_rules(self) -> "AlienContact":
        if not self.contact_id.startswith("AC"):
            raise ValueError("ID must start with 'AC'")
        if (
            self.contact_type == ContactType.PHYSICAL
            and not self.is_verified
        ):
            raise ValueError("Physical contact reports must be verified")
        if (
            self.contact_type == ContactType.TELEPATHIC
            and self.witness_count < 3
        ):
            raise ValueError("Telepathic contact requires at "
                             "least 3 witnesses")
        if self.signal_strength > 7.0 and self.message_received is None:
            raise ValueError("Strong signals (> 7.0) should include "
                             "received messages")
        return self


def show_contact_report(contact_report: AlienContact) -> None:
    print("Valid contact report:")
    print(f"ID: {contact_report.contact_id}")
    print(f"Type: {contact_report.contact_type.value}")
    print(f"Location: {contact_report.location}")
    print(f"Signal: {contact_report.signal_strength}/10")
    print(f"Duration: {contact_report.duration_minutes} minutes")
    print(f"Witnesses: {contact_report.witness_count}")
    print(f"Message: '{contact_report.message_received}'")


def main() -> None:
    report1: dict[str, Any] = {
        "contact_id": "AC_2024_001",
        "timestamp": "2026-01-01",
        "contact_type": "radio",
        "location": "Area 51, Nevada",
        "signal_strength": 8.5,
        "duration_minutes": 45,
        "witness_count": 5,
        "message_received": "Greetings from Zeta Reticuli"
    }
    contact_report1 = AlienContact(**report1)

    report2: dict[str, Any] = {
        "contact_id": "AC_2024_001",
        "timestamp": "2026-01-01",
        "contact_type": "telepathic",
        "location": "Area 51, Nevada",
        "signal_strength": 8.5,
        "duration_minutes": 45,
        "witness_count": 1,
        "message_received": "Greetings from Zeta Reticuli"
    }

    print("Alien Contact Log Validation")
    print("======================================")
    show_contact_report(contact_report1)
    print("\n======================================")

    try:
        contact_report2 = AlienContact(**report2)
        show_contact_report(contact_report2)
    except ValidationError as e:
        error = e.errors()
        message = error[0]["msg"].replace("Value error, ", "")
        print("Expected validation error:")
        print(message)


if __name__ == "__main__":
    main()
