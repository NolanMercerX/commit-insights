from collections import Counter

commits = [
    "Nolan",
    "Alex",
    "Nolan",
    "Emma",
    "Nolan",
    "Emma"
]

result = Counter(commits)

for author, count in result.items():
    print(f"{author}: {count} commits")
