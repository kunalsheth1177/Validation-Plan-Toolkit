from __future__ import annotations

from typing import List

from pydantic import BaseModel, Field, HttpUrl, validator


class Ids(BaseModel):
    prefix: str = Field(..., description="Evidence ID prefix, e.g., EV_2025")

    @validator("prefix")
    def validate_prefix(cls, v: str) -> str:
        if not v or "_" not in v:
            raise ValueError("ids.prefix must include an underscore (e.g., EV_2025)")
        return v


class ValidationPlan(BaseModel):
    title: str
    preconditions: List[str] = Field(default_factory=list)
    steps: List[str] = Field(default_factory=list)
    oracles: List[str] = Field(default_factory=list)
    pass_fail: List[str] = Field(default_factory=list)
    hazards: List[str] = Field(default_factory=list, description="Hazards & mitigations entries")
    ids: Ids
    owners: List[str] = Field(default_factory=list)
    links: List[HttpUrl] = Field(default_factory=list)


class EvidenceItem(BaseModel):
    id: str
    label: str


class EvidenceIndex(BaseModel):
    prefix: str
    items: List[EvidenceItem] = Field(default_factory=list)

