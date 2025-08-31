from .ftypes import FType
from .ferrors import FTypeError, FNameError


class VarTable:
    """
    变量查询表
    """

    def __init__(self) -> None:
        self.vars = {}

    def set_var(self, vname: str, vtype: FType | str) -> None:
        # 注意了, vtype本身就包含数据信息
        self.vars[vname] = vtype

    def get_var(self, vname: str) -> FType:
        vtype = self.vars.get(vname)
        if vtype is None:
            raise FNameError(f"变量{vname}未定义")
        return vtype


class FRuntime:
    def __init__(self) -> None:
        self.vars = VarTable()

    def set_var(self, vname: str, vtype: FType) -> None:
        self.vars.set_var(vname, vtype)

    def get_var(self, vname: str) -> FType:
        return self.vars.get_var(vname)
