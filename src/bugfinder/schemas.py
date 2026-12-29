"""Data shapes shared by the agent, the API, the MCP server and the evals."""

from typing import Self

from pydantic import BaseModel, Field, model_validator


class Location(BaseModel):
    """One place in the repository that likely needs a fix."""

    path: str = Field(min_length=1)
    symbol: str | None = None
    start_line: int = Field(ge=1)
    end_line: int = Field(ge=1)
    reason: str = Field(min_length=1)
    confidence: float = Field(ge=0.0, le=1.0)

    @model_validator(mode="after")
    def check_line_order(self) -> Self:
        if self.end_line < self.start_line:
            raise ValueError("end_line must not be before start_line")
        return self


class LocateResult(BaseModel):
    """Locations for one bug report, most likely first."""

    locations: list[Location]
