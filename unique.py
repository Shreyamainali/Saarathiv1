rows = ["kathmandu", "lalitpur", "KATHMANDU", "pokhara", "lalitpur"]

districts = {r.strip().title() for r in rows}

print(sorted(districts), len(districts))