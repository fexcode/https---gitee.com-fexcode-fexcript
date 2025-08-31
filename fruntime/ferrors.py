class FexError(Exception):
    def __init__(self, error_name, message):
        self._error_name = error_name
        self.message = message

    def __str__(self):
        return f"{self._error_name}: {self.message}"

    def __repr__(self):
        return f"{self._error_name}: {self.message}"


class FTypeError(FexError):
    def __init__(self, message):
        super().__init__(error_name="TypError", message=message)


class FNameError(FexError):
    def __init__(self, message):
        super().__init__(error_name="NameError", message=message)
