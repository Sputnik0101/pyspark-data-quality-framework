def business_rules(df, rules):
    out = []
    for r in rules:
        bad = df.filter(f"NOT ({r['expr']})").count()
        out.append({"name": r["name"], "expr": r["expr"], "failed_rows": bad})
    return out
