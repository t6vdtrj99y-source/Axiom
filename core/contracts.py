from abc import ABC, abstractmethod

class ModuleInput:  ##Gets everything that'll be used
    def __init__(self, files, settings):
        self.files = files
        self.settings = settings

class ModuleResult: ##Stores everything that will be shown 
    def __init__(self, status, data, messages):
        self.status = status
        self.data = data
        self.messages = messages

class BaseModule(ABC):

    @abstractmethod
    def validate(self, module_input: ModuleInput):
        pass

    @abstractmethod
    def execute(self, module_input: ModuleInput) -> ModuleResult:
        pass