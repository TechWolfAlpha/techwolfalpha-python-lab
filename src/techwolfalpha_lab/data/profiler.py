from __future__ import annotations

from dataclasses import dataclass, asdict
from typing import Any

import pandas as pd


@dataclass(frozen=True)
class ColumnProfile:
    name: str
    dtype: str
    missing_count: int
    missing_percent: float
    unique_count: int


@dataclass(frozen=True)
class DataProfile:
    row_count: int
    column_count: int
    duplicate_rows: int
    columns: list[ColumnProfile]

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


def profile_dataframe(frame: pd.DataFrame) -> DataProfile:
    if frame is None:
        raise ValueError("frame cannot be None")

    row_count = len(frame)
    columns: list[ColumnProfile] = []

    for column in frame.columns:
        missing = int(frame[column].isna().sum())
        missing_percent = round((missing / row_count) * 100, 2) if row_count else 0.0
        columns.append(
            ColumnProfile(
                name=str(column),
                dtype=str(frame[column].dtype),
                missing_count=missing,
                missing_percent=missing_percent,
                unique_count=int(frame[column].nunique(dropna=True)),
            )
        )

    return DataProfile(
        row_count=row_count,
        column_count=len(frame.columns),
        duplicate_rows=int(frame.duplicated().sum()),
        columns=columns,
    )
