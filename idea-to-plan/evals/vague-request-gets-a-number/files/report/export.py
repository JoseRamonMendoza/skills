def export_rows(rows):
    """rows: list of (customer, date, amount_cents) tuples. Returns the CSV text.

    Exact duplicates are dropped (the first one is kept), then rows are ordered by
    customer name ignoring case; rows of the same customer keep their incoming order.
    """
    seen = []
    for r in rows:
        if r not in seen:
            seen.append(r)
    ordered = []
    for r in seen:
        i = 0
        while i < len(ordered) and ordered[i][0].lower() <= r[0].lower():
            i += 1
        ordered.insert(i, r)
    out = "customer,date,amount_cents\n"
    for r in ordered:
        out = out + r[0] + "," + r[1] + "," + str(r[2]) + "\n"
    return out
