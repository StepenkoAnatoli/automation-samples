"""Make a draft scope for one fixed-price sample. Never uploads input files."""
import json
import sys


def scope(kind,units,minutes,sessions,setup,price):
    if kind not in ("csv-cleanup","api-to-csv"):
        raise ValueError("Unknown sample")
    if any(type(v) is not int or v<1 for v in (units,minutes,sessions,setup,price)):
        raise ValueError("Enter positive whole units, minutes and quote cents")
    acceptance = ("Every input row is accepted, rejected with a reason, or recorded as a duplicate."
                  if kind=="csv-cleanup" else
                  "Reconcile page count and product IDs, report skipped pages and verify Hebrew text.")
    return dict(sample=kind,units_per_run=units,quote_cents=price,
                current_minutes=minutes*sessions,delivery_minutes=setup,
                acceptance=acceptance,deliverables=["local script","sample output","reconciliation report"],
                next_step="Confirm file variants and exceptions" if kind=="csv-cleanup" else
                          "Confirm authorized read access, page limits and export fields")


if __name__=="__main__":
    print(json.dumps(scope(**json.load(sys.stdin)),indent=2))
