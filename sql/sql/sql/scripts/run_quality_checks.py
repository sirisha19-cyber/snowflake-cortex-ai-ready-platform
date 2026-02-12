import os
import sys
from dataclasses import dataclass
from typing import List

@dataclass
class CheckResult:
    name: str
    passed: bool
    details: str

def check_not_null(rows: List[dict], col: str, name: str) -> CheckResult:
    nulls = [r for r in rows if r.get(col) in (None, "")]
    passed = len(nulls) == 0
    return CheckResult(name=name, passed=passed, details=f"null_count={len(nulls)}")

def mock_load_sample_accounts():
    return [
        {"ACCOUNT_ID": "A1", "ACCOUNT_NAME": "Acme", "INDUSTRY": "SaaS", "REGION": "US"},
        {"ACCOUNT_ID": "A2", "ACCOUNT_NAME": "Globex", "INDUSTRY": "Retail", "REGION": "EU"},
    ]

def main():
    # This script runs in MOCK mode. In production, fetch rows from Snowflake.
    accounts = mock_load_sample_accounts()

    results = [
        check_not_null(accounts, "ACCOUNT_ID", "accounts_account_id_not_null"),
        check_not_null(accounts, "ACCOUNT_NAME", "accounts_account_name_not_null"),
    ]

    failed = [r for r in results if not r.passed]
    for r in results:
        print(f"[{'PASS' if r.passed else 'FAIL'}] {r.name} -> {r.details}")

    if failed:
        print("\nQuality checks failed.")
        sys.exit(1)

    print("\nAll quality checks passed.")
    sys.exit(0)

if __name__ == "__main__":
    main()
