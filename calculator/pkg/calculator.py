class Calculator:
    def __init__(self):
        # Maps operator symbols to functions that perform the math
        self.operators = {
            "+": lambda a, b: a + b,
            "-": lambda a, b: a - b,
            "*": lambda a, b: a * b,
            "/": lambda a, b: a / b,
        }

        # Defines which operators should happen first
        # Higher number = higher priority
        self.precedence = {
            "+": 1,
            "-": 1,
            "*": 2,
            "/": 2,
        }

    def evaluate(self, expression):
        # Return None if the expression is empty or only spaces
        if not expression or expression.isspace():
            return None

        # Remove outer whitespace and split into tokens
        # Example: "3 * 4 + 5" -> ["3", "*", "4", "+", "5"]
        tokens = expression.strip().split()

        # Evaluate the tokenized infix expression
        return self._evaluate_infix(tokens)

    def _evaluate_infix(self, tokens):
        # Stack of numbers
        values = []

        # Stack of operators
        operators = []

        # Process each token in order
        for token in tokens:
            if token in self.operators:
                # While there's an operator waiting that has
                # higher or equal precedence, apply it first
                while (
                    operators
                    and operators[-1] in self.operators
                    and self.precedence[operators[-1]] >= self.precedence[token]
                ):
                    self._apply_operator(operators, values)

                # Push the current operator onto the stack
                operators.append(token)
            else:
                # Try to treat the token as a number
                try:
                    values.append(float(token))
                except ValueError:
                    # If it isn't a valid number, raise an error
                    raise ValueError(f"invalid token: {token}")

        # Apply any remaining operators after reading all tokens
        while operators:
            self._apply_operator(operators, values)

        # A valid expression should leave exactly one final result
        if len(values) != 1:
            raise ValueError("invalid expression")

        # Return the final answer
        return values[0]

    def _apply_operator(self, operators, values):
        # If there are no operators, nothing to do
        if not operators:
            return

        # Take the most recent operator
        operator = operators.pop()

        # Need at least two values to apply an operator
        if len(values) < 2:
            raise ValueError(f"not enough operands for operator {operator}")

        # Pop the two most recent values
        # Order matters: a operator b
        b = values.pop()
        a = values.pop()

        # Compute the result and push it back onto the values stack
        values.append(self.operators[operator](a, b))
