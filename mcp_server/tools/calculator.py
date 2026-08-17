# Nexus/mcp_server/tools/calculator.py
import re

def calculate(expression: str) -> str:
    """Evaluates basic mathematical expressions safely."""
    try:
        # Sanitize input: allow only numbers, basic operators, spaces, and parentheses
        cleaned_expr = expression.strip()
        if not re.match(r'^[0-9+\-*/().\s^%]+$', cleaned_expr):
            return "Error: Expression contains invalid or unsafe characters."
        
        # Replace '^' with Python power operator '**'
        python_expr = cleaned_expr.replace('^', '**')
        
        # Evaluate mathematical expression with safe environmentglobals
        result = eval(python_expr, {"__builtins__": None}, {})
        return f"Result: {result}"
        
    except ZeroDivisionError:
        return "Error: Division by zero is undefined."
    except Exception as e:
        return f"Error evaluating expression: {str(e)}"