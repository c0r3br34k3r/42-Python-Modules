from datetime import datetime
from enum import Enum

from pydantic import BaseModel, Field, model_validator  # pyright: ignore[reportUnknownVariableType]


class ContactType(str, Enum):
    """Available types of reported alien contact."""

    RADIO = "radio"
    VISUAL = "visual"
    PHYSICAL = "physical"
    TELEPATHIC = "telepathic"


class AlienContact(BaseModel):
    """Validate an alien contact report and its business rules."""

    contact_id: str = Field(min_length=5, max_length=15)
    timestamp: datetime
    location: str = Field(min_length=3, max_length=100)
    contact_type: ContactType
    signal_strength: float = Field(ge=0.0, le=10.0)
    duration_minutes: int = Field(ge=1, le=1440)
    witness_count: int = Field(ge=1, le=100)
    message_received: str | None = Field(default=None, max_length=500)
    is_verified: bool = False

    @model_validator(mode="after")
    def validate_business_rules(self) -> "AlienContact":
        """Check contact ID and type-specific report requirements."""
        if not self.contact_id.startswith("AC"):
            raise ValueError('Contact ID must start with "AC"')
        if self.contact_type is ContactType.PHYSICAL and not self.is_verified:
            raise ValueError("Physical contact reports must be verified")
        if (
            self.contact_type is ContactType.TELEPATHIC
            and self.witness_count < 3
        ):
            raise ValueError(
                "Telepathic contact requires at least 3 witnesses"
            )
        if (
            self.signal_strength > 7.0
            and not (self.message_received and self.message_received.strip())
        ):
            raise ValueError("Strong signals must include a received message")
        return self


def main() -> None:
    """Display valid and invalid alien contact reports."""
    print("Alien Contact Log Validation")
    print("======================================")
    contact = AlienContact(
        contact_id="AC_2024_001",
        timestamp=datetime(2024, 4, 1, 22, 15),
        location="Area 51, Nevada",
        contact_type=ContactType.RADIO,
        signal_strength=8.5,
        duration_minutes=45,
        witness_count=5,
        message_received="Greetings from Zeta Reticuli",
    )
    print("Valid contact report:")
    print(f"ID: {contact.contact_id}")
    print(f"Type: {contact.contact_type.value}")
    print(f"Location: {contact.location}")
    print(f"Signal: {contact.signal_strength}/10")
    print(f"Duration: {contact.duration_minutes} minutes")
    print(f"Witnesses: {contact.witness_count}")
    print(f"Message: '{contact.message_received}'")
    print("\n======================================")
    try:
        AlienContact(
            contact_id="AC_BAD_001",
            timestamp=datetime(2024, 4, 1, 22, 15),
            location="Mars Base",
            contact_type=ContactType.TELEPATHIC,
            signal_strength=5.0,
            duration_minutes=12,
            witness_count=2,
        )
    except Exception as error:
        print("Expected validation error:")
        print(error)


if __name__ == "__main__":
    main()
