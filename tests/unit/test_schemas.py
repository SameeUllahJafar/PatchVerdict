import pytest
from pydantic import ValidationError

from bugfinder.schemas import LocateResult, Location


def test_valid_location() -> None:
    location = Location(
        path="auth/validators.py",
        symbol="normalize_email",
        start_line=10,
        end_line=18,
        reason="Does not lowercase the email.",
        confidence=0.8,
    )

    assert LocateResult(locations=[location]).locations[0].symbol == "normalize_email"


@pytest.mark.parametrize(
    ("start_line", "end_line", "confidence"),
    [(10, 9, 0.5), (0, 5, 0.5), (1, 5, 1.5)],
    ids=["end-before-start", "line-zero", "confidence-above-one"],
)
def test_bad_values_are_rejected(start_line: int, end_line: int, confidence: float) -> None:
    with pytest.raises(ValidationError):
        Location(
            path="a.py",
            start_line=start_line,
            end_line=end_line,
            reason="x",
            confidence=confidence,
        )
