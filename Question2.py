class IncompleteDataError(Exception): pass

def ledger_reader(text):
    for line in text.splitlines():
        if not line.strip():
            raise IncompleteDataError("Empty line in ledger")
        yield line.strip()

ledger_text = """2026-03-01,Deposit,1000
2026-03-02,Withdrawal,200

2026-03-03,Deposit,500
2026-03-04,Withdrawal,100"""

gen = ledger_reader(ledger_text)
try:
    for entry in gen:
        print("Processing:", entry)
except IncompleteDataError as e:
    print("Warning:", e)
    # Resume or exit safely
    try:
        for entry in gen:
            print("Resuming:", entry)
    except IncompleteDataError:
        print("Second empty line found, exiting.")
