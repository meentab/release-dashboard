import pandas as pd
import streamlit as st
from pathlib import Path

from src.decision import decide
from src.metrics import calculate
from src.summary import summarize

st.title("Release Readiness Dashboard")
app_dir = Path(__file__).resolve().parent
runs = pd.read_csv(app_dir / "data" / "test_runs.csv")
defects = pd.read_csv(app_dir / "data" / "defects.csv")
metrics = calculate(runs, defects)
decision, failed = decide(metrics)

(st.success if decision == "GO" else st.error)(f"Decision: {decision}")
for reason in failed:
    st.write(f"- {reason}")

columns = st.columns(3)
for i, (name, value) in enumerate(metrics.items()):
    columns[i % 3].metric(name.replace("_", " ").title(), value)

st.subheader("Pass rate by run (%)")
st.bar_chart(runs.assign(passed=runs["status"].eq("pass") * 100).groupby("run")["passed"].mean())
st.subheader("Open defects by severity")
st.bar_chart(defects[defects["status"] == "open"]["severity"].value_counts())

if st.button("Write AI summary"):
    st.write(summarize(decision, metrics, failed))
