from rapidfuzz import fuzz
import pandas as pd

AUTO_APPROVE_THRESHOLD = 0.85
REVIEW_THRESHOLD = 0.20


def calculate_match(record1, record2):

    score = 0
    reasons = []

    # GSTIN
    if pd.notna(record1["gstin"]) and pd.notna(record2["gstin"]):

        if record1["gstin"] == record2["gstin"]:

            score += 0.5
            reasons.append("GSTIN Exact Match")

    # PAN
    if pd.notna(record1["pan"]) and pd.notna(record2["pan"]):

        if record1["pan"] == record2["pan"]:

            score += 0.2
            reasons.append("PAN Exact Match")

    # Name similarity
    name_score = fuzz.token_sort_ratio(
        str(record1["business_name"]),
        str(record2["business_name"])
    ) / 100

    score += name_score * 0.2

    reasons.append(f"Name Similarity: {round(name_score*100)}%")

    # Address similarity
    address_score = fuzz.token_sort_ratio(
        str(record1["address"]),
        str(record2["address"])
    ) / 100

    score += address_score * 0.1

    reasons.append(f"Address Similarity: {round(address_score*100)}%")

    return round(score, 2), reasons


def generate_matches(df):

    matches = []

    for i in range(len(df)):

        for j in range(i + 1, len(df)):

            r1 = df.iloc[i]
            r2 = df.iloc[j]

            score, reasons = calculate_match(r1, r2)

            decision = "Reject"

            if score >= AUTO_APPROVE_THRESHOLD:
                decision = "Auto Approved"

            elif score >= REVIEW_THRESHOLD:
                decision = "Needs Review"

            matches.append({

                "record_1": r1["record_id"],
                "record_2": r2["record_id"],

                "business_1": r1["business_name"],
                "business_2": r2["business_name"],

                "score": score,

                "decision": decision,

                "reasons": " | ".join(reasons)

            })

    return pd.DataFrame(matches)