from .ferrors import FTypeError


# 元类, 记录继承信息
class FTypeMeta(type):
    registry: dict[str, type] = {}  # {tname: class}

    def __new__(mcls, name, bases, ns, **kw):
        cls = super().__new__(mcls, name, bases, ns, **kw)

        # 只处理继承自 FType 的类（不含 FType 自己）
        if any(issubclass(b, FType) and b is not FType for b in bases):
            tname = getattr(cls, "tname", None)
            if isinstance(tname, str) and tname:  # 必须是非空字符串
                mcls.registry[tname] = cls
        return cls


class FType(metaclass=FTypeMeta):
    def __init__(self, tname, value=None):
        self.tname = tname
        self.value = value

        self._value2display: str = str(self.value)

    def __str__(self) -> str:
        return f"{self.tname}:\t{self._value2display}"

    def __repr__(self) -> str:
        return f"{self.tname.capitalize()}({self._value2display})"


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

        assert isinstance(value, (int, float)), FTypeError("值必须为数字")
        self.value = value

        super().__init__("number", self.value)

    def __add__(self, other):
        if isinstance(other, FNumber):
            return FNumber(self.value + other.value)
        else:
            return FNumber(self.value + other)

    def __sub__(self, other):
        if isinstance(other, FNumber):
            return FNumber(self.value - other.value)
        else:
            return FNumber(self.value - other)

    def __mul__(self, other):
        if isinstance(other, FNumber):
            return FNumber(self.value * other.value)
        else:
            return FNumber(self.value * other)

    def __truediv__(self, other):
        if isinstance(other, FNumber):
            return FNumber(self.value / other.value)
        else:
            return FNumber(self.value / other)

    def __floordiv__(self, other):
        if isinstance(other, FNumber):
            return FNumber(self.value // other.value)
        else:
            return FNumber(self.value // other)

    def __mod__(self, other):
        if isinstance(other, FNumber):
            return FNumber(self.value % other.value)
        else:
            return FNumber(self.value % other)

    def __pow__(self, other):
        if isinstance(other, FNumber):
            return FNumber(self.value**other.value)
        else:
            return FNumber(self.value**other)

    def __radd__(self, other):
        return FNumber(other + self.value)

    def __rsub__(self, other):
        return FNumber(other - self.value)

    def __rmul__(self, other):
        return FNumber(other * self.value)

    def __rtruediv__(self, other):
        return FNumber(other / self.value)

    def __rfloordiv__(self, other):
        return FNumber(other // self.value)

    def __rmod__(self, other):
        return FNumber(other % self.value)

    def __rpow__(self, other):
        return FNumber(other**self.value)
