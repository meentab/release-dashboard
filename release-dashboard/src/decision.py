RULES = [
    ("pass_rate", ">=", 95),
    ("leakage", "<=", 10),
    ("flaky_tests", "<=", 2),
    ("coverage", ">=", 90),
    ("open_critical", "<=", 0),
    ("open_high", "<=", 1),
]


def decide(metrics: dict) -> tuple[str, list[str]]:
    failed = []
    for name, operator, limit in RULES:
        value = metrics[name]
        passed = value >= limit if operator == ">=" else value <= limit
        if not passed:
            failed.append(f"{name} is {value}, needs {operator} {limit}")
    return ("NO-GO" if failed else "GO"), failed
