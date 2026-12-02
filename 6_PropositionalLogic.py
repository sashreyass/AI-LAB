from itertools import product

# Helper for logical implication
def imp(a, b):
    return (not a) or b

# 1. Take symbols from user
symbols_input = input("Enter propositional symbols separated by commas (e.g., P, Q, R): ")
symbols = [s.strip() for s in symbols_input.split(",") if s.strip()]

# 2. Take KB python-like logical expression
print("\nEnter the Knowledge Base (KB) expression.")
print("You can use 'm[\'Symbol\']' and standard python logical operators: 'and', 'or', 'not', and the implication helper 'imp(a, b)'.")
kb_expr_string = input("KB Expression (e.g., imp(m['P'], m['R']) and imp(m['Q'], not m['R'])): ")

# 3. Take Query python-like logical expression
query_name = input("\nEnter query name (e.g., P => R): ")
query_expr_string = input(f"Enter expression for query '{query_name}' (e.g., imp(m['P'], m['R'])): ")

# Generate all truth assignments
assignments = [
    dict(zip(symbols, values))
    for values in product([False, True], repeat=len(symbols))
]

# Dynamic KB and Query evaluation functions
def KB(m):
    return eval(kb_expr_string, {"imp": imp, "not": lambda x: not x, "m": m})

query_fn = lambda m: eval(query_expr_string, {"imp": imp, "not": lambda x: not x, "m": m})

# Print the truth table
header = "   ".join(f"{s:<5}" for s in symbols) + "   KB"
print("\n" + header)
print("-" * (len(header) + 4))

for m in assignments:
    row = "   ".join(f"{str(m[s]):<5}" for s in symbols)
    try:
        kb_val = KB(m)
        print(f"{row}   {str(kb_val):<5}")
    except Exception as e:
        print(f"Error evaluating KB for assignment {m}: {e}")
        break

# Check entailment
try:
    entails = all(
        query_fn(m)
        for m in assignments
        if KB(m)
    )
    print(f"\nEntailment Results:")
    print(f"KB entails {query_name}? {entails}")
except Exception as e:
    print(f"\nError evaluating entailment: {e}")
