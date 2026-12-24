import pandas as pd

from src.decision import decide
from src.metrics import calculate


def test_sample_data_is_go():
    metrics = calculate(pd.read_csv("data/test_runs.csv"), pd.read_csv("data/defects.csv"))
    assert metrics["pass_rate"] == 95.0
    assert metrics["flaky_tests"] == 1
    assert metrics["coverage"] == 90.0
    assert decide(metrics)[0] == "GO"


def test_open_critical_defect_blocks_release():
    defects = pd.read_csv("data/defects.csv")
    defects.loc[0, "status"] = "open"
    metrics = calculate(pd.read_csv("data/test_runs.csv"), defects)
    assert decide(metrics)[0] == "NO-GO"
