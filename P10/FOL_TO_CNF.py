
import re

skolem_count = 0
variable_count = 0



def convert_symbols(expr):
    expr = re.sub(r'\bforall\b', '∀', expr)
    expr = re.sub(r'\bexists\b', '∃', expr)
    expr = expr.replace('<->', '↔')
    expr = expr.replace('->', '→')
    expr = expr.replace('~', '¬')
    expr = expr.replace('&', '∧')
    expr = expr.replace('|', '∨')
    return expr



def tokenize(expr):
    pattern = r'∀|∃|¬|∧|∨|→|↔|\(|\)|,|[A-Za-z_][A-Za-z0-9_]*'
    return re.findall(pattern, expr)



def parse(tokens):
    pos = 0

    def expression():
        nonlocal pos

        if pos >= len(tokens):
            raise ValueError("Unexpected end of expression")

        if tokens[pos] in ('∀', '∃'):
            quantifier = tokens[pos]
            pos += 1
            variable = tokens[pos]
            pos += 1

            body = expression()
            return (quantifier, variable, body)

        if tokens[pos] == '¬':
            pos += 1
            return ('NOT', expression())

        if tokens[pos] == '(':
            pos += 1
            left = expression()

            if pos < len(tokens) and tokens[pos] in ('∧', '∨', '→', '↔'):
                op = tokens[pos]
                pos += 1
                right = expression()

                if pos >= len(tokens) or tokens[pos] != ')':
                    raise ValueError("Missing closing parenthesis")

                pos += 1
                return (op, left, right)

            if pos >= len(tokens) or tokens[pos] != ')':
                raise ValueError("Missing closing parenthesis")

            pos += 1
            return left

        name = tokens[pos]
        pos += 1

        if pos < len(tokens) and tokens[pos] == '(':
            pos += 1
            args = []

            while pos < len(tokens) and tokens[pos] != ')':
                args.append(tokens[pos])
                pos += 1

                if pos < len(tokens) and tokens[pos] == ',':
                    pos += 1

            if pos >= len(tokens):
                raise ValueError("Missing closing parenthesis")

            pos += 1
            return ('PRED', name, args)

        return ('PRED', name, [])

    left = expression()

    if pos < len(tokens) and tokens[pos] in ('∧', '∨', '→', '↔'):
        op = tokens[pos]
        pos += 1
        right = expression()
        left = (op, left, right)

    if pos != len(tokens):
        raise ValueError("Invalid expression")

    return left


def display(node):
    if node[0] == 'PRED':
        return node[1] + (
            '(' + ', '.join(node[2]) + ')' if node[2] else ''
        )

    if node[0] in ('∀', '∃'):
        return node[0] + node[1] + ' ' + display(node[2])

    if node[0] == 'NOT':
        return '¬' + display(node[1])

    return '(' + display(node[1]) + ' ' + node[0] + ' ' + display(node[2]) + ')'


def eliminate_implications(node):
    if node[0] == 'PRED':
        return node

    if node[0] in ('∀', '∃'):
        return (node[0], node[1],
                eliminate_implications(node[2]))

    if node[0] == 'NOT':
        return ('NOT', eliminate_implications(node[1]))

    op = node[0]
    a = eliminate_implications(node[1])
    b = eliminate_implications(node[2])

    if op == '→':
        return ('∨', ('NOT', a), b)

    if op == '↔':
        return (
            '∧',
            ('∨', ('NOT', a), b),
            ('∨', ('NOT', b), a)
        )

    return (op, a, b)


def move_negations(node, neg=False):
    if node[0] == 'NOT':
        return move_negations(node[1], not neg)

    if node[0] == 'PRED':
        return ('NOT', node) if neg else node

    if node[0] in ('∀', '∃'):
        q = node[0]

        if neg:
            q = '∃' if q == '∀' else '∀'

        return (q, node[1], move_negations(node[2], neg))

    op = node[0]

    if neg:
        op = '∨' if op == '∧' else '∧'

    return (
        op,
        move_negations(node[1], neg),
        move_negations(node[2], neg)
    )


def standardize(node):
    global variable_count

    if node[0] == 'PRED':
        return node

    if node[0] == 'NOT':
        return ('NOT', standardize(node[1]))

    if node[0] in ('∀', '∃'):
        variable_count += 1
        new_var = node[1] + str(variable_count)
        body = substitute(node[2], node[1], new_var)

        return (node[0], new_var, standardize(body))

    return (
        node[0],
        standardize(node[1]),
        standardize(node[2])
    )


def substitute(node, old, new):
    if node[0] == 'PRED':
        return (
            'PRED',
            node[1],
            [new if x == old else x for x in node[2]]
        )

    if node[0] == 'NOT':
        return ('NOT', substitute(node[1], old, new))

    if node[0] in ('∀', '∃'):
        if node[1] == old:
            return node

        return (node[0], node[1],
                substitute(node[2], old, new))

    return (
        node[0],
        substitute(node[1], old, new),
        substitute(node[2], old, new)
    )


def move_quantifiers(node):
    if node[0] in ('∀', '∃'):
        q, var, body = node
        prefix, matrix = move_quantifiers(body)
        return [(q, var)] + prefix, matrix

    if node[0] in ('∧', '∨'):
        p1, a = move_quantifiers(node[1])
        p2, b = move_quantifiers(node[2])
        return p1 + p2, (node[0], a, b)

    return [], node


def skolemize(prefix, matrix):
    global skolem_count

    universals = []

    for q, var in prefix:
        if q == '∀':
            universals.append(var)
        else:
            skolem_count += 1

            if universals:
                skolem = 'f' + str(skolem_count) + (
                    '(' + ', '.join(universals) + ')'
                )
            else:
                skolem = 'c' + str(skolem_count)

            matrix = replace_variable(matrix, var, skolem)

    return matrix


def replace_variable(node, old, new):
    if node[0] == 'PRED':
        return (
            'PRED',
            node[1],
            [new if x == old else x for x in node[2]]
        )

    if node[0] == 'NOT':
        return ('NOT', replace_variable(node[1], old, new))

    return (
        node[0],
        replace_variable(node[1], old, new),
        replace_variable(node[2], old, new)
    )


def to_cnf(node):
    if node[0] == 'PRED' or node[0] == 'NOT':
        return node

    if node[0] == '∧':
        return ('∧', to_cnf(node[1]), to_cnf(node[2]))

    a = to_cnf(node[1])
    b = to_cnf(node[2])

    if a[0] == '∧':
        return (
            '∧',
            to_cnf(('∨', a[1], b)),
            to_cnf(('∨', a[2], b))
        )

    if b[0] == '∧':
        return (
            '∧',
            to_cnf(('∨', a, b[1])),
            to_cnf(('∨', a, b[2]))
        )

    return ('∨', a, b)


def simplify(node):
    if node[0] in ('PRED', 'NOT'):
        return node

    left = simplify(node[1])
    right = simplify(node[2])

    if left == right:
        return left

    return (node[0], left, right)


def convert_to_cnf(expr):
    global skolem_count, variable_count

    skolem_count = 0
    variable_count = 0

    expr = convert_symbols(expr)

    tokens = tokenize(expr)
    F = parse(tokens)

    F = eliminate_implications(F)
    F = move_negations(F)
    F = standardize(F)

    prefix, F = move_quantifiers(F)

    F = skolemize(prefix, F)

    F = to_cnf(F)
    F = simplify(F)

    return display(F)


print("FIRST ORDER LOGIC TO CNF CONVERTER")
print("----------------------------------")

expression = input("Enter First Order Logic expression: ")

try:
    result = convert_to_cnf(expression)

    print("\nExpected CNF:")
    print(result)

except (ValueError, IndexError, RecursionError) as e:
    print("Error:", e)
