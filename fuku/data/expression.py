"""Tiny, safe expressions for spreadsheet cells.

Conditions:  skill.element != Almighty and foe.Endurance < self.Endurance
Numbers:     0.25, 15%, LIGHT_ST, AIL_HIGH*0.8

Nothing but comparisons, and/or/not, + - * / and attribute reads on the objects you
pass in can run, so a cell can never do anything else. A bare word that is not one of
the given names is a string, so `Fire` means "Fire" and you rarely need quotes.
"""
import ast
import operator

BINARY = {ast.Add: operator.add, ast.Sub: operator.sub,
          ast.Mult: operator.mul, ast.Div: operator.truediv}
COMPARE = {ast.Eq: operator.eq, ast.NotEq: operator.ne, ast.Lt: operator.lt,
           ast.LtE: operator.le, ast.Gt: operator.gt, ast.GtE: operator.ge,
           ast.In: lambda a, b: a in b, ast.NotIn: lambda a, b: a not in b}
ALLOWED = (ast.Constant, ast.Name, ast.Attribute, ast.BoolOp, ast.UnaryOp, ast.BinOp,
           ast.Compare, ast.Tuple, ast.List, ast.And, ast.Or, ast.Not, ast.USub,
           ast.Load, *BINARY, *COMPARE)


class ExprError(ValueError):
    pass


class View:
    """What an expression may read: a fixed set of named values."""

    def __init__(self, **values):
        self.__dict__["_values"] = values

    def __getattr__(self, name):
        try:
            return self.__dict__["_values"][name]
        except KeyError:
            raise ExprError(f"unknown field '{name}'") from None


class Expr:
    def __init__(self, text, roots):
        self.text, self.roots = text, set(roots)
        try:
            self.tree = ast.parse(text.strip(), mode="eval").body
        except SyntaxError:
            raise ExprError(f"cannot read '{text}'") from None
        self.words, self.fields = set(), set()   # fields: (root, attribute) pairs
        for node in ast.walk(self.tree):
            if not isinstance(node, ALLOWED):
                raise ExprError(f"'{text}' uses something that is not allowed")
            if isinstance(node, ast.Name) and node.id not in self.roots:
                self.words.add(node.id)
            if isinstance(node, ast.Attribute):
                if node.attr.startswith("_"):
                    raise ExprError(f"'{text}' uses something that is not allowed")
                if isinstance(node.value, ast.Name) and node.value.id in self.roots:
                    self.fields.add((node.value.id, node.attr))

    def run(self, names):
        return self._run(self.tree, names)

    def _run(self, n, names):
        run = lambda x: self._run(x, names)
        if isinstance(n, ast.Constant):
            return n.value
        if isinstance(n, ast.Name):
            return names[n.id] if n.id in self.roots else n.id
        if isinstance(n, ast.Attribute):
            owner = run(n.value)
            if not isinstance(owner, View):
                raise ExprError(f"'{self.text}': cannot read '.{n.attr}' here")
            return getattr(owner, n.attr)
        if isinstance(n, ast.BoolOp):
            values = (run(v) for v in n.values)
            return all(values) if isinstance(n.op, ast.And) else any(values)
        if isinstance(n, ast.UnaryOp):
            return (not run(n.operand)) if isinstance(n.op, ast.Not) else -run(n.operand)
        if isinstance(n, ast.BinOp):
            return BINARY[type(n.op)](run(n.left), run(n.right))
        if isinstance(n, ast.Compare):
            left = run(n.left)
            for op, right in zip(n.ops, n.comparators):
                right = run(right)
                if not COMPARE[type(op)](left, right):
                    return False
                left = right
            return True
        return tuple(run(x) for x in n.elts)          # Tuple, List


def condition(text, roots=("self", "foe", "skill")):
    return Expr(text, roots)


def number(text, constants):
    """A number cell: 0.25, 15%, or an expression over the constants."""
    text = (text or "").strip()
    if text.endswith("%"):
        return number(text[:-1], constants) / 100
    expr = Expr(text, constants)
    if expr.words:
        raise ExprError(f"unknown name '{sorted(expr.words)[0]}'")
    value = expr.run(constants)
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise ExprError(f"'{text}' is not a number")
    return float(value)
