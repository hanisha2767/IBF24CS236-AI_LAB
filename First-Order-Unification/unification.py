import ast


def parse(node):
    if isinstance(node, ast.Name):
        return node.id
    if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and not node.keywords:
        return node.func.id, tuple(parse(arg) for arg in node.args)
    raise ValueError("Use names and function calls, such as f(v_x, alice).")


def is_variable(term):
    return isinstance(term, str) and term.startswith("v_")


def substitute(term, bindings):
    if isinstance(term, tuple):
        name, args = term
        return name, tuple(substitute(arg, bindings) for arg in args)
    if term in bindings:
        return substitute(bindings[term], bindings)
    return term


def occurs(variable, term):
    if isinstance(term, tuple):
        return any(occurs(variable, arg) for arg in term[1])
    return variable == term


def unify(left, right):
    pending = [(left, right)]
    bindings = {}
    while pending:
        left, right = pending.pop()
        left, right = substitute(left, bindings), substitute(right, bindings)
        if left == right:
            continue
        if is_variable(right) and not is_variable(left):
            left, right = right, left
        if is_variable(left):
            if occurs(left, right):
                return None
            bindings[left] = right
        elif isinstance(left, tuple) and isinstance(right, tuple):
            if left[0] != right[0] or len(left[1]) != len(right[1]):
                return None
            pending.extend(zip(left[1], right[1]))
        else:
            return None
    return {var: substitute(term, bindings) for var, term in bindings.items()}


def show(term):
    if isinstance(term, tuple):
        name, args = term
        return name + "(" + ", ".join(map(show, args)) + ")"
    return term


if __name__ == "__main__":
    print("Variables start with v_. Example: likes(v_x, food(apple))")
    try:
        left = parse(ast.parse(input("First term: ").strip(), mode="eval").body)
        right = parse(ast.parse(input("Second term: ").strip(), mode="eval").body)
        result = unify(left, right)
        if result is None:
            print("Cannot unify.")
        elif not result:
            print("Already identical. No substitutions needed.")
        else:
            for variable, term in sorted(result.items()):
                print(f"{variable} = {show(term)}")
    except (SyntaxError, ValueError):
        print("Invalid term.")
