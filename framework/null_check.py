from pyspark.sql.functions import col

def null_check(df, columns):
    return {c: df.filter(col(c).isNull()).count() for c in columns}
