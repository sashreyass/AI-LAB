#Unification

def occurs(var, expr):
    if var == expr:
        return True
    if isinstance(expr, tuple):
        return any(occurs(var, x) for x in expr)
    return False


def apply_subst(expr, subst):
    if isinstance(expr, str) and expr in subst:
        return apply_subst(subst[expr], subst)
    if isinstance(expr, tuple):
        return tuple(apply_subst(x, subst) for x in expr)
    return expr


def unify(x, y, subst=None):
    if subst is None:
        subst = {}

    x = apply_subst(x, subst)
    y = apply_subst(y, subst)

    if x == y:
        return subst

    if isinstance(x, str) and x.startswith("?"):
        if occurs(x, y):
            return None
        subst[x] = y
        return subst

    if isinstance(y, str) and y.startswith("?"):
        if occurs(y, x):
            return None
        subst[y] = x
        return subst

    if isinstance(x, tuple) and isinstance(y, tuple):
        if len(x) != len(y) or x[0] != y[0]:
            return None

        for a, b in zip(x[1:], y[1:]):
            subst = unify(a, b, subst)
            if subst is None:
                return None

        return subst

    return None


# Case 1: Unification successful
p1 = ("Knows", "?x", "John")
p2 = ("Knows", "Mary", "?y")

result = unify(p1, p2)

print("CASE 1: Unification")
if result is not None:
    print("Unification Successful")
    print("Substitution:", result)
else:
    print("Unification Failed")


# Case 2: Unification unsuccessful
p3 = ("Knows", "John", "Mary")
p4 = ("Likes", "John", "Mary")

result = unify(p3, p4)

print("\nCASE 2: Non-Unification")
if result is not None:
    print("Unification Successful")
    print("Substitution:", result)
else:
    print("Unification Failed")