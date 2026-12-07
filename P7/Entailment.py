
import itertools
import re

def extract_symbols(kb, query):
    expression = " ".join(kb) + " " + query
    symbols = re.findall(r'\b[A-Z]\b', expression)
    return sorted(set(symbols))

def convert_expression(expression):
    expression = re.sub(r'\bV\b', '∨', expression)
    expression = expression.replace("→", ">>")
    expression = expression.replace("↔", "==")
    expression = expression.replace("∧", " and ")
    expression = expression.replace("∨", " or ")
    expression = expression.replace("¬", " not ")
    return expression

def evaluate(expression, assignment):
    expression = convert_expression(expression)

    parts = expression.split(">>")

    if len(parts) > 1:
        left = evaluate(parts[0], assignment)
        right = evaluate(">>".join(parts[1:]), assignment)
        return (not left) or right

    for symbol, value in assignment.items():
        expression = re.sub(
            r'\b' + symbol + r'\b',
            str(value),
            expression
        )

    return eval(expression)

def check_entailment(kb, query):
    symbols = extract_symbols(kb, query)

    assignments = itertools.product(
        [False, True], repeat=len(symbols)
    )

    for values in assignments:
        assignment = dict(zip(symbols, values))

        kb_value = all(
            evaluate(statement, assignment)
            for statement in kb
        )

        if kb_value:
            query_value = evaluate(query, assignment)

            if not query_value:
                print("NOT ENTAILED")
                print("Counterexample:")

                print(", ".join(
                    symbol + " = " +
                    ("TRUE" if value else "FALSE")
                    for symbol, value in assignment.items()
                ))

                return False

    print("ENTAILED")
    return True

print("CHECK ENTAILMENT")

n = int(input("Enter number of statements in KB: "))

kb = []

for i in range(n):
    statement = input("Enter KB statement: ")
    kb.append(statement)

query = input("Enter Query: ")

check_entailment(kb, query)
