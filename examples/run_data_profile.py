import pandas as pd

from techwolfalpha_lab.data.profiler import profile_dataframe

frame = pd.DataFrame(
    {
        "ticket_id": [1001, 1002, 1003, 1003],
        "priority": ["high", "medium", "low", "low"],
        "resolution_hours": [4.5, 12.0, None, None],
    }
)

profile = profile_dataframe(frame)
print(profile.to_dict())
