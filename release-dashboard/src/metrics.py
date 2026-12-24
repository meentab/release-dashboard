import pandas as pd

TOTAL_REQUIREMENTS = 10


def calculate(runs: pd.DataFrame, defects: pd.DataFrame) -> dict:
    latest = runs[runs["run"] == runs["run"].max()]
    outcomes = runs.groupby("test_id")["status"].nunique()
    open_defects = defects[defects["status"] == "open"]
    return {
        "pass_rate": round(100 * (latest["status"] == "pass").mean(), 1),
        "leakage": round(100 * (defects["found_in"] == "production").mean(), 1),
        "flaky_tests": int((outcomes > 1).sum()),
        "coverage": round(100 * runs["requirement"].nunique() / TOTAL_REQUIREMENTS, 1),
        "open_critical": int((open_defects["severity"] == "critical").sum()),
        "open_high": int((open_defects["severity"] == "high").sum()),
    }
