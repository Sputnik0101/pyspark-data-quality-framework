import json
from .null_check import null_check
from .duplicate_check import duplicate_check
from .schema_validation import schema_check
from .rule_engine import business_rules

class DataQualityEngine:
    def __init__(self, df, config: dict):
        self.df = df
        self.config = config

    def run(self):
        report = {"dataset": self.config.get("dataset_name", "unknown")}
        if "null_check" in self.config:
            report["null_check"] = null_check(self.df, self.config["null_check"]["columns"])
        if "duplicate_check" in self.config:
            report["duplicate_check"] = duplicate_check(self.df, self.config["duplicate_check"]["key_columns"])
        if "schema_check" in self.config:
            report["schema_check"] = schema_check(self.df, self.config["schema_check"]["expected_schema"])
        if "business_rules" in self.config:
            report["business_rules"] = business_rules(self.df, self.config["business_rules"]["rules"])
        return report

    def to_json(self, report):
        return json.dumps(report, indent=2)
