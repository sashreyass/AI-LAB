# Propositional Logic

from itertools import product

# Logical implication: a => b
def imp(a, b):
    return (not a) or b


# Propositions
symbols = ["P", "Q", "R"]


# Knowledge Base (KB)
def KB(m):
    return (
        imp(m["Q"], m["P"])
        and imp(m["P"], not m["Q"])
        and (m["Q"] or m["R"])
    )


# Queries to test
queries = {
    "R": lambda m: m["R"],
    "R => P": lambda m: imp(m["R"], m["P"]),
    "Q => R": lambda m: imp(m["Q"], m["R"]),
}


# Generate all truth assignments
assignments = [
    dict(zip(symbols, values))
    for values in product([False, True], repeat=len(symbols))
]


# Print the truth table
print("P       Q       R       KB")
print("-" * 32)

for m in assignments:
    print(
        f"{str(m['P']):<8}"
        f"{str(m['Q']):<8}"
        f"{str(m['R']):<8}"
        f"{str(KB(m)):<8}"
    )


# Check entailment
print("\nEntailment Results:")

for name, query in queries.items():
    entails = all(
        query(m)
        for m in assignments
        if KB(m)
    )

    print(f"KB entails {name}? {entails}")