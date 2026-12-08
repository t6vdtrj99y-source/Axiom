import csv

from core.contracts import BaseModule, ModuleInput, ModuleResult


class SpreadsheetReconciliation(BaseModule):
    Dictionaries = []
    def validate(self, module_input: ModuleInput):
        return len(module_input.files) == 2
    
    def execute(self, module_input: ModuleInput) -> ModuleResult:
        
        for arquivo in module_input.files:
            data = {}
            with open(arquivo, encoding="utf-8-sig", newline="") as entrada:
                for linha in csv.DictReader(entrada):
                    data[linha["id"]] = linha["valor"]
                self.Dictionaries.append(data)
        if self.Dictionaries[0] != self.Dictionaries[1]:
            return ModuleResult(
                status="success",
                data={},
                messages=["Spreadsheet reconciliation completed. Difference spotted"]
            )
        else:
            return ModuleResult(
                status="success",
                data={},
                messages=["Spreadsheet reconciliation completed. Perfect!"]
            ) 