from itertools import product


def instantiate(atom, bindings):
    return tuple(bindings.get(part, part) for part in atom)


def show(atom):
    predicate, *args = atom
    return predicate + "(" + ", ".join(args) + ")"


def forward_chain(facts, rules, query):
    known = set(facts)
    constants = sorted({part for atom in facts for part in atom[1:]})
    while True:
        if query in known:
            return True
        new_facts = {}
        for premises, conclusion in rules:
            atoms = (*premises, conclusion)
            variables = sorted({arg for atom in atoms for arg in atom[1:]
                                if arg.startswith("?")})
            for values in product(constants, repeat=len(variables)):
                bindings = dict(zip(variables, values))
                required = [instantiate(atom, bindings) for atom in premises]
                result = instantiate(conclusion, bindings)
                if result not in known and all(atom in known for atom in required):
                    new_facts.setdefault(result, required)
        if not new_facts:
            return False
        for result, required in new_facts.items():
            print(" and ".join(map(show, required)), "->", show(result))
        known.update(new_facts)


if __name__ == "__main__":
    # Function-free Horn rules. Variables begin with ?.
    facts = [("parent", "ana", "ben"), ("parent", "ben", "cara")]
    rules = [
        ((("parent", "?x", "?y"),), ("ancestor", "?x", "?y")),
        ((("parent", "?x", "?y"), ("ancestor", "?y", "?z")),
         ("ancestor", "?x", "?z")),
    ]
    print("Facts:", ", ".join(map(show, facts)))
    for premises, conclusion in rules:
        print("Rule:", " and ".join(map(show, premises)), "->", show(conclusion))
    query = tuple(input("Query as three words (example: ancestor ana cara): ").lower().split())
    if len(query) != 3 or query[0] not in {"parent", "ancestor"}:
        print("Enter parent or ancestor followed by two names.")
    else:
        print("Proved." if forward_chain(facts, rules, query) else "Not entailed.")
