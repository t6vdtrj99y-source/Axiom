class ClientConfig:
    def __init__(self, enabled_modules, module_settings):
        self.enabled_modules = enabled_modules
        self.module_settings = module_settings

    def is_enabled(self, module_name):
        return module_name in self.enabled_modules

    def get_settings(self, module_name):
        return self.module_settings.get(module_name, {})