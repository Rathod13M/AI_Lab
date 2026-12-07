
import re
import itertools

def tokenize(expression):
    pattern = r'<->|->|↔|→|∧|∨|¬|[()~!^|]|[A-Za-z][A-Za-z0-9_]*'
    tokens = re.findall(pattern, expression)
    return [t.upper() if t.isalpha() else t for t in tokens]

def parse(expression):
    tokens = tokenize(expression)
    pos = [0]

    def accept(*values):
        if pos[0] < len(tokens) and tokens[pos[0]] in values:
            value = tokens[pos[0]]
            pos[0] += 1
            return value
        return None

    def parse_iff():
        left = parse_imp()
        while accept("↔", "<->"):
            right = parse_imp()
            left = ("iff", left, right)
        return left

    def parse_imp():
        left = parse_or()
        if accept("→", "->"):
            right = parse_imp()
            return ("imp", left, right)
        return left

    def parse_or():
        left = parse_and()
        while accept("∨", "V", "|"):
            right = parse_and()
            left = ("or", left, right)
        return left

    def parse_and():
        left = parse_not()
        while accept("∧", "^"):
            right = parse_not()
            left = ("and", left, right)
        return left

    def parse_not():
        if accept("¬", "~", "!"):
            return ("not", parse_not())

        if accept("("):
            result = parse_iff()
            if not accept(")"):
                raise ValueError("Missing closing parenthesis")
            return result

        if pos[0] < len(tokens):
            symbol = tokens[pos[0]]
            if re.fullmatch(r'[A-Z][A-Z0-9_]*', symbol) and symbol != "V":
                pos[0] += 1
                return symbol

        raise ValueError("Invalid expression")

    result = parse_iff()

    if pos[0] != len(tokens):
        raise ValueError("Invalid expression")

    return result


def convert_to_nnf(expression, neg=False):
    if isinstance(expression, str):
        return ("not", expression) if neg else expression

    op = expression[0]

    if op == "not":
        return convert_to_nnf(expression[1], not neg)

    if op == "imp":
        a, b = expression[1], expression[2]
        expression = ("or", ("not", a), b)
        return convert_to_nnf(expression, neg)

    if op == "iff":
        a, b = expression[1], expression[2]
        expression = (
            "and",
            ("or", ("not", a), b),
            ("or", ("not", b), a)
        )
        return convert_to_nnf(expression, neg)

    if op in ("and", "or"):
        new_op = op

        if neg:
            new_op = "or" if op == "and" else "and"

        return (
            new_op,
            convert_to_nnf(expression[1], neg),
            convert_to_nnf(expression[2], neg)
        )


def is_tautology(clause):
    for literal in clause:
        if literal.startswith("¬"):
            opposite = literal[1:]
        else:
            opposite = "¬" + literal

        if opposite in clause:
            return True

    return False


def convert_to_cnf(expression):
    expression = convert_to_nnf(expression)

    def cnf(node):
        if isinstance(node, str):
            return [frozenset([node])]

        if node[0] == "not":
            return [frozenset(["¬" + node[1]])]

        left = cnf(node[1])
        right = cnf(node[2])

        if node[0] == "and":
            return left + right

        result = []

        for c1 in left:
            for c2 in right:
                clause = c1 | c2

                if not is_tautology(clause):
                    result.append(clause)

        return result

    return cnf(expression)


def resolve(c1, c2):
    resolvents = set()

    for literal in c1:
        if literal.startswith("¬"):
            opposite = literal[1:]
        else:
            opposite = "¬" + literal

        if opposite in c2:
            new_clause = (c1 - {literal}) | (c2 - {opposite})

            if not is_tautology(new_clause):
                resolvents.add(frozenset(new_clause))

    return resolvents


def display_clause(clause):
    if not clause:
        return "□"

    literals = sorted(
        clause,
        key=lambda x: x.replace("¬", "")
    )

    return "(" + " ∨ ".join(literals) + ")"


def resolution_prove(kb, query):
    clauses = set()

    for statement in kb:
        expression = parse(statement)
        clauses.update(convert_to_cnf(expression))

    query_expression = parse(query)
    negated_query = ("not", query_expression)

    clauses.update(convert_to_cnf(negated_query))

    print("\nClauses:")

    for clause in sorted(clauses, key=lambda c: sorted(c)):
        print(display_clause(clause))

    while True:
        new_clauses = set()

        clause_list = list(clauses)

        for c1, c2 in itertools.combinations(clause_list, 2):
            resolvents = resolve(c1, c2)

            for resolvent in resolvents:
                if not resolvent:
                    print("\nResolve",
                          display_clause(c1),
                          "with",
                          display_clause(c2),
                          "to derive □")

                    print("\nPROVED")
                    return True

                if resolvent not in clauses:
                    new_clauses.add(resolvent)

        if not new_clauses:
            print("\nNOT PROVED")
            return False

        for clause in new_clauses:
            clauses.add(clause)


print("RESOLUTION PROVE")

n = int(input("Enter number of statements in KB: "))

kb = []

for i in range(n):
    statement = input("Enter KB statement: ")
    kb.append(statement)

query = input("Enter Query: ")

resolution_prove(kb, query)
