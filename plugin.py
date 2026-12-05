from collections import Counter

from airframe import operation


@operation
def failed_payments(ctx, service="payments"):
    """Count failed payments from the error logs."""
    reasons = Counter(entry["message"] for entry in ctx.logs.read(service, level="error"))
    return {"failed": sum(reasons.values()), "reasons": dict(reasons)}
