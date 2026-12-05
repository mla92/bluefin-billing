from airframe.testing import LocalRuntime

LOGS = [
    {"service": "payments", "level": "error", "message": "card declined"},
    {"service": "payments", "level": "error", "message": "card declined"},
    {"service": "payments", "level": "error", "message": "timeout"},
    {"service": "payments", "level": "info", "message": "payment ok"},
]


def test_counts_failed_payments_by_reason():
    result = LocalRuntime(logs=LOGS).call("failed_payments")
    assert result == {"failed": 3, "reasons": {"card declined": 2, "timeout": 1}}


def test_no_errors_means_no_failed_payments():
    assert LocalRuntime().call("failed_payments") == {"failed": 0, "reasons": {}}
