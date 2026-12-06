"""Module 4: the claim decision, in plain Python. No AI call, no files, no database.

claim_decision.py (given) gathers everything this function needs and calls it.
"""

from datetime import date


def decide_claim(claim: dict, rules: dict, earlier_claims: list[dict], today: date) -> dict:
    """Decide one confirmed claim with three rules.

    claim: employee_id, grade (a text such as "3", or "" if unknown), vendor,
           expense_date (YYYY-MM-DD), amount (rupees, a number).
    rules: {"meal_limit": {"1": 1500.0, "2": 2000.0, "3": 2500.0}, "max_age_days": 30}
    earlier_claims: this employee's claims already on file, each with vendor and expense_date.
    today: the course's business date.

    The three rules, in this order:
    - FIN-001 meal limit: amount at or under the limit for the employee's grade passes.
    - FIN-003 deadline: an expense at most max_age_days old passes (30 days passes, 31 fails).
    - FIN-008 duplicate: refused if an earlier claim has the same vendor and date. Vendors match
      ignoring capitals and extra spaces ("Cafe  Aroma" is "CAFE AROMA"). Build a set of
      (vendor, date) pairs from earlier_claims, so each check is one lookup.

    Return {"decision": ..., "decided_by": ..., "checks": [...]}:
    - "refused" with decided_by "FIN-008" if a duplicate, else "FIN-003" if past the deadline;
    - "approved" with decided_by "AUTO-001" only if all three rules pass;
    - otherwise "manager_review" with decided_by "" (for example over the meal limit, or no
      limit known for the grade): anything not clearly fine goes to a person, never to approval.
    Each check is {"rule_id": ..., "name": ..., "checked": "<what was compared>", "passed": True/False}.
    """
    # Step 1: Parse the expense date from string to date object
    expense_date = date.fromisoformat(claim["expense_date"])
    
    # Step 2: Build the duplicate detection set once from earlier claims
    # Normalize vendor: lowercase, collapse whitespace
    earlier_set = set()
    for earlier in earlier_claims:
        normalized_vendor = " ".join(earlier["vendor"].lower().split())
        earlier_set.add((normalized_vendor, earlier["expense_date"]))
    
    # Step 3: Normalize the current claim's vendor the same way
    normalized_current_vendor = " ".join(claim["vendor"].lower().split())
    
    # Initialize checks list
    checks = []
    
    # Step 4: FIN-001 - Meal limit check
    grade = claim["grade"]
    amount = claim["amount"]
    meal_limits = rules["meal_limit"]
    
    if grade in meal_limits:
        limit = meal_limits[grade]
        fin001_passed = amount <= limit
        checks.append({
            "rule_id": "FIN-001",
            "name": "Meal limit for grade",
            "checked": f"₹{amount:,.2f} against limit ₹{limit:,.2f} for grade {grade}",
            "passed": fin001_passed
        })
    else:
        # No known limit for this grade - cannot verify, so it fails
        checks.append({
            "rule_id": "FIN-001",
            "name": "Meal limit for grade",
            "checked": f"grade '{grade}' not found in meal limits",
            "passed": False
        })
        fin001_passed = False
    
    # Step 5: FIN-003 - Deadline check
    max_age_days = rules["max_age_days"]
    age_days = (today - expense_date).days
    fin003_passed = age_days <= max_age_days
    
    checks.append({
        "rule_id": "FIN-003",
        "name": "Claim age deadline",
        "checked": f"{age_days} days old, deadline is {max_age_days} days",
        "passed": fin003_passed
    })
    
    # Step 6: FIN-008 - Duplicate check
    is_duplicate = (normalized_current_vendor, claim["expense_date"]) in earlier_set
    fin008_passed = not is_duplicate
    
    if is_duplicate:
        checks.append({
            "rule_id": "FIN-008",
            "name": "Duplicate claim check",
            "checked": f"vendor '{normalized_current_vendor}' on {claim['expense_date']} matches earlier claim",
            "passed": False
        })
    else:
        checks.append({
            "rule_id": "FIN-008",
            "name": "Duplicate claim check",
            "checked": f"vendor '{normalized_current_vendor}' on {claim['expense_date']} is unique",
            "passed": True
        })
    
    # Step 7: Decision logic with proper precedence
    # Duplicate (FIN-008) wins over deadline (FIN-003) for refusals
    if not fin008_passed:
        return {"decision": "refused", "decided_by": "FIN-008", "checks": checks}
    elif not fin003_passed:
        return {"decision": "refused", "decided_by": "FIN-003", "checks": checks}
    elif not fin001_passed:
        # Meal limit failed or grade unknown - send to manager review
        return {"decision": "manager_review", "decided_by": "", "checks": checks}
    else:
        # All three checks passed - approve
        return {"decision": "approved", "decided_by": "AUTO-001", "checks": checks}
