import pandas as pd

def validate_df(df):
    errors = []
    required = ["timestamp", "temp_c", "humidity", "location"]
    for col in required:
        if col not in df.columns:
            errors.append(f"Missing column: {col}")
    if errors:
        return False, errors
    if df["temp_c"].min() < 2 or df["temp_c"].max() > 8:
        errors.append("Temperature out of range 2 to 8-Cold chain Breached")
    if df["humidity"].min() < 60 or df["humidity"].max() > 70:
        errors.append("Humidity out of range 60 to 70 - Humidity Breached")
    if df["pressure"].min() < 1000 or df["pressure"].max() > 1020:
        errors.append("Pressure out of range 1000 to 1020 - Pressure Breached")
    if df.isnull().sum().sum() > 0:
        errors.append("Missing values found")
    if errors:
        return False, errors
    return True, ["All checks passed"]
