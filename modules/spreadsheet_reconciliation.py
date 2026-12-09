import csv

from core.contracts import BaseModule, ModuleInput, ModuleResult


class SpreadsheetReconciliation(BaseModule):
    
    Dictionaries = []
    def validate(self, module_input: ModuleInput):
        return len(module_input.files) == 2
    
    def execute(self, module_input: ModuleInput) -> ModuleResult:
        chaves = []
        chaves_faltantes = []
        for arquivo in module_input.files:
            data = {}
            with open(arquivo, encoding="utf-8-sig", newline="") as entrada:
                for linha in csv.DictReader(entrada):
                    data[linha["id"]] = linha["valor"]
                self.Dictionaries.append(data)
        for chave in self.Dictionaries[0]:
            if chave not in self.Dictionaries[1]:
                            chaves_faltantes.append (chave)
            elif self.Dictionaries[0][chave] == self.Dictionaries[1][chave]:
                pass
            else:
                chaves.append(chave)
            
            primeira = set(self.Dictionaries[0])
            segunda = set(self.Dictionaries[1])
            sobressalentes = segunda - primeira

        if self.Dictionaries[0] != self.Dictionaries[1]:
            print(chaves)
            print(chaves_faltantes)
            print(sobressalentes)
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