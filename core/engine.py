from core.contracts import ModuleInput


class Engine:
    def __init__(self, config):
        self.config = config
        self.modules = {}

    def register_module(self, name, module):
        self.modules[name] = module

    def run(self, files):
        results = {}

        for name, module in self.modules.items():
            if not self.config.is_enabled(name):
                continue

            settings = self.config.get_settings(name)
            module_input = ModuleInput(files, settings)

            results[name] = module.execute(module_input)

        return results