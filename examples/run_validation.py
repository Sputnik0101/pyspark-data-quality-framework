import json
from pyspark.sql import SparkSession
from framework import DataQualityEngine

spark = SparkSession.builder.master("local[*]").appName("dq-example").getOrCreate()
df = spark.read.option("header", True).csv("sample_data/sales.csv")

config = json.load(open("configs/sales_dq_config.json", "r", encoding="utf-8"))
engine = DataQualityEngine(df, config)

report = engine.run()
print(engine.to_json(report))
