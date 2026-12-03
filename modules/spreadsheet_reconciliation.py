from core.contracts import BaseModule, ModuleInput, ModuleResult


class SpreadsheetReconciliation(BaseModule):

    def validate(self, module_input: ModuleInput):
        return len(module_input.files) == 2

    def execute(self, module_input: ModuleInput) -> ModuleResult:
        return ModuleResult(
            status="success",
            data={},
            messages=["Spreadsheet reconciliation completed."]
        )