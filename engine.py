"""Schedule user-supplied travel candidates with explicit time and cost limits."""
def plan(candidates, days, profile, daily_minutes, daily_budget):
    if type(days) is not int or not 1 <= days <= 30 or daily_minutes <= 0 or daily_budget < 0:
        raise ValueError("Invalid trip constraints")
    for c in candidates:
        if c["minutes"] <= 0 or c["cost"] < 0 or c.get("transfer_minutes", 0) < 0:
            raise ValueError("Invalid activity duration or cost")
    ranked = sorted(candidates, key=lambda c: (profile in c.get("profiles", []), bool(c.get("source_url"))), reverse=True)
    schedule = [{"day": i+1, "activities": [], "minutes": 0, "cost": 0} for i in range(days)]
    unscheduled = []
    for c in ranked:
        duration = c["minutes"] + c.get("transfer_minutes", 0)
        for day in schedule:
            if day["minutes"] + duration <= daily_minutes and day["cost"] + c["cost"] <= daily_budget:
                day["activities"].append(c)
                day["minutes"] += duration
                day["cost"] += c["cost"]
                break
        else:
            unscheduled.append(c)
    return {"days": schedule, "unscheduled": unscheduled, "warnings": ["Candidate facts, opening hours and transfer estimates are not independently verified.", "Budget excludes costs not entered. Profile tags indicate preference, not verified accessibility or safety."]}
