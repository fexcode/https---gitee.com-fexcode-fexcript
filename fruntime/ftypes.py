from .ferrors import FTypError


class FType:
    def __init__(self, name, value=None):
        self.name = name
        self.value = value

        self._value2display: str = str(self.value or "无")

    def __str__(self) -> str:
        return f"{self.name}:\t{self._value2display}"

    def __repr__(self) -> str:
        return f"FType({self.name}, {self._value2display})"


class FNumber(FType):
    def __init__(self, value, auto_transform=True):
        """
        auto_transform 意思是: 如果 value 是一个字符串, 则尝试将其转换为数字
        """

        if auto_transform and isinstance(value, str):
            try:
                value = float(value)
            except ValueError:
                pass

        assert isinstance(value, (int, float)), FTypError("值必须为数字")
        self.value = value

        super().__init__("number", self.value)
