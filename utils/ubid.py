def assign_ubids(matches_df):

    ubid_map = {}
    counter = 1001

    approved = matches_df[
        matches_df["decision"] == "Auto Approved"
    ]

    for _, row in approved.iterrows():

        r1 = row["record_1"]
        r2 = row["record_2"]

        existing = ubid_map.get(r1) or ubid_map.get(r2)

        if existing:
            ubid = existing
        else:
            ubid = f"UBID-{counter}"
            counter += 1

        ubid_map[r1] = ubid
        ubid_map[r2] = ubid

    return ubid_map