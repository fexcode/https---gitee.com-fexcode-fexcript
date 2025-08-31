import lark
from lark.visitors import Interpreter
from lark import Tree
from fruntime.ftypes import FNumber


# 加载文法文件
with open("fexcript.lark", encoding="utf-8") as f:
    grammar = f.read()

parser = lark.Lark(grammar, parser="lalr")


class FexInterpreter(Interpreter):
    def __init__(self):
        super().__init__()
        self.vars = {}

    def number(self, tree: Tree):
        value = tree.children[0]
        return FNumber(value)

    # -----------------基础运算-----------------
    def add(self, tree: Tree):
        left = self.visit(tree.children[0])
        right = self.visit(tree.children[1])
        return left + right

    def sub(self, tree: Tree):
        left = self.visit(tree.children[0])
        right = self.visit(tree.children[1])
        return left - right

    def mul(self, tree: Tree):
        left = self.visit(tree.children[0])
        right = self.visit(tree.children[1])
        return left * right

    def div(self, tree: Tree):
        left = self.visit(tree.children[0])
        right = self.visit(tree.children[1])
        return left / right

    def floordiv(self, tree: Tree):
        left = self.visit(tree.children[0])
        right = self.visit(tree.children[1])
        return left // right

    def mod(self, tree: Tree):
        left = self.visit(tree.children[0])
        right = self.visit(tree.children[1])
        return left % right

    def pow(self, tree: Tree):
        left = self.visit(tree.children[0])
        right = self.visit(tree.children[1])
        return left**right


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
