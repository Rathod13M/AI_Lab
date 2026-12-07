
import re

def is_variable(term):
    return term.islower() and term.isalnum()

def is_constant(term):
    return term[0].isupper() or term.isdigit()

def parse_term(expression):
    expression = expression.strip()

    match = re.match(r'^([a-zA-Z][a-zA-Z0-9_]*)\s*\((.*)\)$', expression)

    if not match:
        return expression

    name = match.group(1)
    args = []
    content = match.group(2)
    depth = 0
    start = 0

    for i, char in enumerate(content):
        if char == '(':
            depth += 1
        elif char == ')':
            depth -= 1
        elif char == ',' and depth == 0:
            args.append(parse_term(content[start:i]))
            start = i + 1

    args.append(parse_term(content[start:]))

    return (name, args)

def apply_substitution(term, theta):
    if isinstance(term, str):
        while term in theta:
            term = theta[term]
        return term

    name, args = term

    return (
        name,
        [apply_substitution(arg, theta) for arg in args]
    )

def occurs(variable, term, theta):
    term = apply_substitution(term, theta)

    if term == variable:
        return True

    if isinstance(term, tuple):
        return any(occurs(variable, arg, theta)
                   for arg in term[1])

    return False

def unify(expression1, expression2):
    theta = {}

    equations = [
        (parse_term(expression1), parse_term(expression2))
    ]

    while equations:
        s, t = equations.pop(0)

        s = apply_substitution(s, theta)
        t = apply_substitution(t, theta)

        if s == t:
            continue

        elif isinstance(s, str) and is_variable(s):
            if occurs(s, t, theta):
                return None

            theta[s] = t

            for key in theta:
                theta[key] = apply_substitution(theta[key], theta)

            equations = [
                (apply_substitution(a, theta),
                 apply_substitution(b, theta))
                for a, b in equations
            ]

        elif isinstance(t, str) and is_variable(t):
            if occurs(t, s, theta):
                return None

            theta[t] = s

            for key in theta:
                theta[key] = apply_substitution(theta[key], theta)

            equations = [
                (apply_substitution(a, theta),
                 apply_substitution(b, theta))
                for a, b in equations
            ]

        elif isinstance(s, tuple) and isinstance(t, tuple):
            if s[0] != t[0] or len(s[1]) != len(t[1]):
                return None

            for a, b in zip(s[1], t[1]):
                equations.append((a, b))

        else:
            return None

    return theta

def format_term(term):
    if isinstance(term, str):
        return term

    name, args = term

    return name + "(" + ", ".join(
        format_term(arg) for arg in args
    ) + ")"

def main():
    expression1 = input("Expression 1: ")
    expression2 = input("Expression 2: ")

    theta = unify(expression1, expression2)

    if theta is None:
        print("Expected Result: FAILURE")
    else:
        print("MGU: θ = {", end="")

        substitutions = []

        for variable, value in theta.items():
            substitutions.append(
                variable + " / " + format_term(value)
            )

        print(", ".join(substitutions), end="")
        print("}")

        print("Result: Unification successful.")

main()
