from core.config import ClientConfig
from core.engine import Engine
from modules.spreadsheet_reconciliation import SpreadsheetReconciliation


config = ClientConfig(
    enabled_modules=["spreadsheet"],
    module_settings={}
)

engine = Engine(config)

engine.register_module(
    "spreadsheet",
    SpreadsheetReconciliation()
)

results = engine.run(["esperado.csv", "recebido.csv"])

for name, result in results.items():
    print(f"Module: {name}")
    print(f"Status: {result.status}")
    print(f"Data: {result.data}")
    print(f"Messages: {result.messages}")