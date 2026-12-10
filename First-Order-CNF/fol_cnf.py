from itertools import count


def nnf(formula, negated=False):
    """Remove implications and move negations down to predicates."""
    op, *args = formula
    if op == "implies":
        left, right = args
        return nnf(("or", ("not", left), right), negated)
    if op == "not":
        return nnf(args[0], not negated)

    opposite = {"and": "or", "or": "and", "all": "exists", "exists": "all"}
    if op in {"and", "or"}:
        return (opposite[op] if negated else op,
                nnf(args[0], negated), nnf(args[1], negated))
    if op in {"all", "exists"}:
        return (opposite[op] if negated else op, args[0], nnf(args[1], negated))
    return ("not", formula) if negated else formula


def term_text(term, names):
    if isinstance(term, str):
        return names.get(term, term)
    function, *args = term
    return function + "(" + ", ".join(term_text(arg, names) for arg in args) + ")"


def clauses(formula, names, universal, serial):
    op, *args = formula
    if op in {"all", "exists"}:
        variable, body = args
        number = next(serial)
        if op == "all":
            fresh = f"V{number}"
            return clauses(body, {**names, variable: fresh}, universal + (fresh,), serial)
        fresh = f"sk{number}"
        if universal:
            fresh += "(" + ", ".join(universal) + ")"
        return clauses(body, {**names, variable: fresh}, universal, serial)
    if op in {"and", "or"}:
        left = clauses(args[0], names, universal, serial)
        right = clauses(args[1], names, universal, serial)
        if op == "and":
            return left + right
        return [a + b for a in left for b in right]
    negated = op == "not"
    _, predicate, *terms = args[0] if negated else formula
    literal = predicate + "(" + ", ".join(term_text(term, names) for term in terms) + ")"
    return [[("~" if negated else "") + literal]]


if __name__ == "__main__":
    # Use a closed formula. Names beginning with V or sk are reserved for
    # generated variables and Skolem symbols. Atoms use ("atom", name, *terms).
    # A function term is a tuple such as ("father", "x").
    formula = (
        "all", "x",
        ("implies", ("atom", "Student", "x"),
         ("exists", "y", ("and", ("atom", "Course", "y"),
                          ("atom", "Takes", "x", "y"))))
    )
    print("Formula: forall x (Student(x) -> exists y (Course(y) and Takes(x, y)))")
    print("Skolemized CNF (remaining variables are universally quantified):")
    for clause in clauses(nnf(formula), {}, (), count(1)):
        print("(" + " or ".join(clause) + ")")
