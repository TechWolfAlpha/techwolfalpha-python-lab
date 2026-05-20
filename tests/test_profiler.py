import pandas as pd

from techwolfalpha_lab.data.profiler import profile_dataframe


def test_profile_dataframe_counts_rows_columns_and_missing_values() -> None:
    frame = pd.DataFrame({"a": [1, 2, None], "b": ["x", "x", "y"]})

    profile = profile_dataframe(frame)

    assert profile.row_count == 3
    assert profile.column_count == 2
    assert profile.columns[0].missing_count == 1
