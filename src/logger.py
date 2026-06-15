import pandas as pd
import os

from datetime import datetime

LOG_FILE = "logs/incidents.csv"

def initialize_log():

    os.makedirs(
        "logs",
        exist_ok=True
    )

    if not os.path.exists(LOG_FILE):

        df = pd.DataFrame(
            columns=[
                "Timestamp",
                "Event",
                "FatigueScore"
            ]
        )

        df.to_csv(
            LOG_FILE,
            index=False
        )

def log_event(event, score):

    timestamp = datetime.now().strftime(
        "%Y-%m-%d %H:%M:%S"
    )

    df = pd.DataFrame(
        [[timestamp, event, score]],
        columns=[
            "Timestamp",
            "Event",
            "FatigueScore"
        ]
    )

    df.to_csv(
        LOG_FILE,
        mode="a",
        index=False,
        header=False
    )