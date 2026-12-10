from itertools import product

# The knowledge base says P is true and P implies Q.
def knowledge_base(model):
    return model["P"] and (not model["P"] or model["Q"])


def entails(symbol, negated):
    for p, q in product((False, True), repeat=2):
        model = {"P": p, "Q": q}
        query_value = model[symbol] != negated
        if knowledge_base(model) and not query_value:
            return False, model
    return True, None


if __name__ == "__main__":
    print("Knowledge base: P, P -> Q")
    query = input("Query (P, Q, ~P, or ~Q): ").strip().upper()
    if query not in {"P", "Q", "~P", "~Q"}:
        print("Invalid query.")
    else:
        result, counterexample = entails(query[-1], query.startswith("~"))
        print("Entailed." if result else "Not entailed.")
        if counterexample is not None:
            print("Counterexample:", counterexample)
