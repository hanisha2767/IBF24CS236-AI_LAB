from itertools import combinations


def negate(literal):
    return literal[1:] if literal.startswith("~") else "~" + literal


def show(clause):
    return " or ".join(sorted(clause)) if clause else "EMPTY"


def prove(knowledge_base, query):
    clauses = list(knowledge_base)
    assumption = frozenset({negate(query)})
    if assumption not in clauses:
        clauses.append(assumption)
    print("Assume:", show(assumption))

    while True:
        new_clauses = []
        for left, right in combinations(clauses, 2):
            for literal in sorted(left):
                opposite = negate(literal)
                if opposite not in right:
                    continue
                resolvent = (left - {literal}) | (right - {opposite})
                if any(negate(item) in resolvent for item in resolvent):
                    continue
                if resolvent in clauses or resolvent in new_clauses:
                    continue
                print(f"({show(left)}) + ({show(right)}) -> {show(resolvent)}")
                if not resolvent:
                    return True
                new_clauses.append(resolvent)
        if not new_clauses:
            return False
        clauses.extend(new_clauses)


if __name__ == "__main__":
    kb = [frozenset({"P"}), frozenset({"~P", "Q"}), frozenset({"~Q", "R"})]
    print("Knowledge base: P, P -> Q, Q -> R")
    query = input("Query (P, Q, R, or their negations using ~): ").strip().upper()
    if query not in {"P", "Q", "R", "~P", "~Q", "~R"}:
        print("Invalid query.")
    else:
        print("Proved by resolution." if prove(kb, query) else "Not entailed.")
