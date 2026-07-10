arr = [
    {"name": "sai"},
    {"name": "nang"},
    {"name": "sai"},
    {"name": "nang"},
    {"name": "111111"},
]

result = []
seen = set()

for item in arr:
    if item["name"] not in seen:
        seen.add(item["name"])
        result.append(item)

print(result)
