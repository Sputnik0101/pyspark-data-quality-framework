def schema_check(df, expected_schema: dict):
    actual = {f.name: f.dataType.simpleString() for f in df.schema.fields}
    missing = [c for c in expected_schema if c not in actual]
    mismatched = {c: {"expected": expected_schema[c], "actual": actual.get(c)}
                  for c in expected_schema if c in actual and expected_schema[c] != actual[c]}
    extra = [c for c in actual if c not in expected_schema]
    return {"missing": missing, "mismatched": mismatched, "extra": extra}
