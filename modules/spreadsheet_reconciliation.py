import csv
import pandas as pd
from core.contracts import BaseModule, ModuleInput, ModuleResult


class SpreadsheetReconciliation(BaseModule):

    Dictionaries = []

    # Validate the number of files
    def validate(self, module_input: ModuleInput):
        return len(module_input.files) == 2

    def execute(self, module_input: ModuleInput) -> ModuleResult:

        # Initialize result lists
        keys = []
        missing_keys = []

        # Identify duplicate records
        df = pd.read_csv(module_input.files[1])
        self.Duplicated = df.duplicated()
        Duplicated_list = df[self.Duplicated]
        Duplicated_list = Duplicated_list["id"].tolist()

        # Read CSV files and create dictionaries
        for file in module_input.files:
            data = {}
            with open(file, encoding="utf-8-sig", newline="") as entry:
                for row in csv.DictReader(entry):
                    data[row["id"]] = row["valor"]
                self.Dictionaries.append(data)

        # Identify missing and mismatched keys
        for key in self.Dictionaries[0]:
            if key not in self.Dictionaries[1]:
                            missing_keys.append(key)
            elif self.Dictionaries[0][key] == self.Dictionaries[1][key]:
                pass
            else:
                keys.append(key)

            # Identify extra keys
            first = set(self.Dictionaries[0])
            second = set(self.Dictionaries[1])
            extra_keys = second - first

        # Display reconciliation differences
        if self.Dictionaries[0] != self.Dictionaries[1]:
            print(f"Duplicate keys {Duplicated_list}")
            print(f"Mismatched keys {keys}")
            print(f"Missing keys {missing_keys}")
            print(f"Extra keys {extra_keys}")

            # Return result with differences
            return ModuleResult(
                status="success",
                data={},
                messages=["Spreadsheet reconciliation completed. Difference spotted"]

            ) 

        # Return result without dictionary differences
        else:
            return ModuleResult(
                status="success",
                data={},
                messages=["Spreadsheet reconciliation completed. Perfect!"]
            )