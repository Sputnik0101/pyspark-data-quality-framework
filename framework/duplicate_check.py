def duplicate_check(df, key_columns):
    total = df.count()
    distinct = df.dropDuplicates(key_columns).count()
    return {"total": total, "distinct": distinct, "duplicates": total - distinct}
