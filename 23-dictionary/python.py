L = [
    {"category": "fashion", "amount": 3400},
    {"category": "fashion", "amount": 5000},
    {"category": "fashion", "amount": 2000},
    {"category": "electronics", "amount": 2000},
    {"category": "electronics", "amount": 2000},
]

d = {}

for i in L:
    cat = i["category"]
    amt = i["amount"]
    d[cat] = d.get(cat, 0) + amt

for k, v in d.items():
    print(k, ":", v)