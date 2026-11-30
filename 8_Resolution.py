# Forward Chaining

def substitute(pattern, subst):
    """Recursively replaces variables starting with '?' using the substitution dict."""
    if isinstance(pattern, str) and pattern.startswith("?"):
        return subst.get(pattern, pattern)
    if isinstance(pattern, tuple):
        return tuple(substitute(p, subst) for p in pattern)
    return pattern


def match(pattern, fact, subst=None):
    """Unifies a pattern tuple/element against a grounded fact tuple/element."""
    if subst is None:
        subst = {}

    if isinstance(pattern, tuple) and isinstance(fact, tuple):
        if len(pattern) != len(fact):
            return None

        current_subst = subst.copy()
        for p, f in zip(pattern, fact):
            current_subst = match(p, f, current_subst)
            if current_subst is None:
                return None
        return current_subst

    # Variable matching
    if isinstance(pattern, str) and pattern.startswith("?"):
        if pattern in subst:
            return subst.copy() if subst[pattern] == fact else None

        new_subst = subst.copy()
        new_subst[pattern] = fact
        return new_subst

    # Literal matching
    return subst.copy() if pattern == fact else None


def forward_chaining(facts, rules, query):
    facts = list(facts)  # Work on a copy

    while True:
        new_facts = []

        for premises, conclusion in rules:
            matches = [{}]

            # Unify all premises sequentially against the known facts
            for p in premises:
                next_matches = []
                for s in matches:
                    # Apply known bindings to the premise pattern before matching
                    bound_p = substitute(p, s)
                    for f in facts:
                        res = match(bound_p, f, s)
                        if res is not None:
                            next_matches.append(res)
                matches = next_matches

            # Derive new conclusions from successful rule matches
            for s in matches:
                derived_fact = substitute(conclusion, s)
                if derived_fact not in facts and derived_fact not in new_facts:
                    new_facts.append(derived_fact)

        if not new_facts:
            break

        facts.extend(new_facts)

    # Check if query matches any derived or known fact
    for fact in facts:
        res = match(query, fact)
        if res is not None:
            return res, facts

    return False, facts


# --- Knowledge Base & Setup ---

facts = [
    ("American", "Robert"),
    ("Hostile", "Country_A"),
    ("Missile", "M1"),
    ("Sells", "Robert", "M1", "Country_A")
]

rules = [
    # Rule 1: Missiles are weapons
    ([("Missile", "?y")], ("Weapon", "?y")),

    # Rule 2: Crime for an American to sell weapons to hostile nations
    ([
        ("American", "?x"),
        ("Weapon", "?y"),
        ("Hostile", "?z"),
        ("Sells", "?x", "?y", "?z")
    ], ("Criminal", "?x"))
]

query = ("Criminal", "Robert")

# --- Run Forward Chaining ---

result, final_facts = forward_chaining(facts, rules, query)

print("Inferred Knowledge Base:")
for f in final_facts:
    print(" -", f)

print("\nQuery:", query)
if result is not False:
    print("Query proved!")
    print("Substitution:", result)
else:
    print("Query cannot be proved.")