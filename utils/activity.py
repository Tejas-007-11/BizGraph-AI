import pandas as pd
from datetime import datetime


def classify_business(event_date):

    today = datetime(2026, 5, 7)

    event_date = pd.to_datetime(event_date)

    days = (today - event_date).days

    if days <= 180:
        return "Active"

    elif days <= 365:
        return "Dormant"

    else:
        return "Closed"