
import re


def parse_atom(atom):
    atom = atom.strip()
    match = re.fullmatch(r'([A-Za-z_]\w*)\s*\((.*)\)', atom)

    if not match:
        raise ValueError("Invalid predicate: " + atom)

    name = match.group(1)
    args = [x.strip() for x in match.group(2).split(',')]

    return name, args


def display(atom):
    return atom[0] + '(' + ', '.join(atom[1]) + ')'


def is_variable(term):
    return term[0].islower()


def unify(pattern, fact, substitution=None):
    if substitution is None:
        substitution = {}

    if pattern[0] != fact[0]:
        return None

    if len(pattern[1]) != len(fact[1]):
        return None

    substitution = substitution.copy()

    for p, f in zip(pattern[1], fact[1]):

        while p in substitution:
            p = substitution[p]

        if is_variable(p):
            if p != f:
                substitution[p] = f

        elif p != f:
            return None

    return substitution


def apply_substitution(atom, substitution):
    name, args = atom

    new_args = []

    for arg in args:
        while arg in substitution:
            arg = substitution[arg]
        new_args.append(arg)

    return name, new_args


def find_matches(premises, known_facts):
    substitutions = [{}]

    for premise in premises:
        updated = []

        for theta in substitutions:
            current = apply_substitution(premise, theta)

            for fact in known_facts:
                result = unify(current, fact, theta)

                if result is not None and result not in updated:
                    updated.append(result)

        substitutions = updated

        if not substitutions:
            return []

    return substitutions


def forward_chain(facts, rules, query):
    known_facts = list(facts)
    derived_facts = []

    print("\nInitial Knowledge Base:")

    for fact in known_facts:
        print(display(fact))

    changed = True

    while changed:
        changed = False

        for premises, conclusion in rules:

            substitutions = find_matches(premises, known_facts)

            for theta in substitutions:

                new_fact = apply_substitution(conclusion, theta)

                if new_fact not in known_facts:

                    known_facts.append(new_fact)
                    derived_facts.append(new_fact)
                    changed = True

                    print("\nApplied Rule:")
                    print("Premises:", " AND ".join(
                        display(p) for p in premises
                    ))

                    print("Substitution:", theta)
                    print("Derived Fact:", display(new_fact))

                    if unify(new_fact, query) is not None:
                        print("\nPROVED")
                        print("Query:", display(query))
                        print("\nAll Derived Facts:")

                        for fact in derived_facts:
                            print(display(fact))

                        return True

    if query in known_facts:
        print("\nPROVED")
        print("Query:", display(query))

        if derived_facts:
            print("\nAll Derived Facts:")
            for fact in derived_facts:
                print(display(fact))

        return True

    print("\nNOT PROVED")
    print("Query:", display(query))
    print("Reason: No fact or rule derives the query.")

    if derived_facts:
        print("\nDerived Facts:")
        for fact in derived_facts:
            print(display(fact))

    return False


def convert_symbols(expression):
    expression = expression.replace('->', '→')
    expression = expression.replace('&', '∧')
    return expression


def read_rule(rule):
    rule = convert_symbols(rule)

    if '→' not in rule:
        raise ValueError("Rule must contain ->")

    left, right = rule.split('→', 1)

    premises = [
        parse_atom(x)
        for x in left.split('∧')
    ]

    conclusion = parse_atom(right)

    return premises, conclusion


print("FORWARD REASONING USING FIRST ORDER LOGIC")
print("------------------------------------------")

facts = []
rules = []

n = int(input("\nEnter number of facts: "))

for i in range(n):
    fact = input("Enter fact " + str(i + 1) + ": ")
    facts.append(parse_atom(fact))

r = int(input("\nEnter number of rules: "))

for i in range(r):
    rule = input("Enter rule " + str(i + 1) + ": ")
    rules.append(read_rule(rule))

query = input("\nEnter query: ")
query = parse_atom(query)

forward_chain(facts, rules, query)
