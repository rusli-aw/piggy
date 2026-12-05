"""Bundle the raw Larkhall Sep-Nov files into sample.json for the 'Use Larkhall sample' button.
CSVs are embedded as text. PDFs/images are embedded by file name only (matching uses references in names).
Usage: python3 build_sample.py <pack_dir> <out.json>
"""
import json, os, sys
PACK, OUT = sys.argv[1], sys.argv[2]
base = os.path.join(PACK, "clients/larkhall")
files = []
for folder in ["bank", "stripe", "till", "bills", "sales-invoices", "remittances", "card", "receipts"]:
    d = os.path.join(base, folder)
    if not os.path.isdir(d):
        continue
    for name in sorted(os.listdir(d)):
        p = os.path.join(d, name)
        if not os.path.isfile(p):
            continue
        embed = name.endswith(".csv") and (folder == "bank" or name.startswith("payout_reconciliation"))
        files.append({"name": name, "path": f"clients/larkhall/{folder}/{name}",
                      "text": open(p, encoding="utf-8").read() if embed else None})
# last quarter's paperwork, so September payments of August invoices have evidence
prior = os.path.join(PACK, "worked-examples/larkhall")
for folder in ["sales-invoices", "bills"]:
    for name in sorted(os.listdir(os.path.join(prior, folder))):
        if os.path.isfile(os.path.join(prior, folder, name)):
            files.append({"name": name, "path": f"worked-examples/larkhall/{folder}/{name}", "text": None, "prior": True})
json.dump(files, open(OUT, "w"))
print(len(files), "files,", sum(1 for f in files if f["text"]), "with text")
