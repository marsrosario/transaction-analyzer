import json
from pathlib import Path
from decimal import Decimal

def prepare(transactions):
    return [{"id": i, "category": category, "cents": int(Decimal(str(amount))*100)} for i, (amount, category) in enumerate(transactions, 1)]

def summarize(records):
    deposits = sum(max(0, r["cents"]) for r in records)
    withdrawals = sum(max(0, -r["cents"]) for r in records)
    return {"deposits": deposits, "withdrawals": withdrawals, "net": deposits-withdrawals, "count": len(records)}


def build(data, output=None):
    template = Path(__file__).with_name("template.html").read_text(encoding="utf-8")
    payload = json.dumps(data, ensure_ascii=False, allow_nan=False).replace("<", "\\u003c")
    target = Path(output) if output else Path(__file__).with_name("index.html")
    target.write_text(template.replace("__DATA__", payload), encoding="utf-8")
    return target

if __name__ == "__main__":
    sample = json.loads(Path(__file__).with_name("sample_data.json").read_text())
    print(build(prepare(sample)))
