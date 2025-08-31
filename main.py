import lark
from lark.visitors import Interpreter
from fruntime.ftypes import FNumber

with open("grammar.lark", encoding="utf-8") as f:
    grammar = f.read()

parser = lark.Lark(grammar, parser="lalr")


class FexInterpreter(Interpreter):
    def __init__(self):
        super().__init__()
        self.vars = {}

    def number(self, tree: lark.Tree):
        value = tree.children[0]
        print("NUMBER:", value)

        if isinstance(value, str):
            return FNumber(value)
        else:
            raise NotImplementedError()


# ------------------------------------------------
if __name__ == "__main__":
    interp = FexInterpreter()
    while True:
        try:
            text = input("fex> ")
            tree = parser.parse(text)
            print(tree.pretty())
            result = interp.visit(tree)
            print(result)
        except Exception as e:
            print("Error:", e)
