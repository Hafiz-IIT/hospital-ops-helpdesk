from __future__ import annotations

from dataclasses import dataclass


EMERGENCY_PHRASES = (
    "can't breathe",
    "cannot breathe",
    "unconscious",
    "severe chest pain",
    "heavy bleeding",
    "stroke symptoms",
)

ROUTES = {
    "appointment": "scheduling",
    "billing": "billing",
    "records": "medical_records",
    "facilities": "facilities",
}


@dataclass(frozen=True)
class HelpRequest:
    category: str
    message: str
    patient_reference: str | None = None

    def __post_init__(self) -> None:
        if not isinstance(self.category, str) or not isinstance(self.message, str):
            raise ValueError("category and message must be strings")
        if self.patient_reference is not None and not isinstance(self.patient_reference, str):
            raise ValueError("patient_reference must be a string or None")


def _normalize_message(message: str) -> str:
    # Preserve apostrophes for contractions; normalize punctuation and spacing.
    normalized = "".join(
        character if character.isalnum() or character in {" ", "'"} else " "
        for character in message.casefold()
    )
    return " ".join(normalized.split())


def route(request: HelpRequest) -> dict:
    message = _normalize_message(request.message)
    if any(phrase in message for phrase in EMERGENCY_PHRASES):
        return {
            "route": "emergency",
            "status": "ESCALATE",
            "message": "Seek immediate emergency assistance from qualified local emergency/clinical services.",
        }

    category = request.category.strip().casefold()
    if category not in ROUTES:
        return {
            "route": None,
            "status": "ASK",
            "message": "Select an administrative category: appointment, billing, records, or facilities.",
        }

    if category in {"billing", "records"} and not request.patient_reference:
        return {
            "route": ROUTES[category],
            "status": "ASK",
            "message": "A patient/reference identifier is required for this administrative request.",
        }

    return {
        "route": ROUTES[category],
        "status": "ROUTE",
        "message": "Administrative request routed for human handling.",
    }


if __name__ == "__main__":
    print(route(HelpRequest("appointment", "I need to reschedule my visit.")))
