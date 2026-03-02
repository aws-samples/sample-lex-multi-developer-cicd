import ast
import operator
import re
from typing import Any

# Safe operators for expression evaluation
SAFE_OPERATORS = {
    ast.Eq: operator.eq,
    ast.NotEq: operator.ne,
    ast.Lt: operator.lt,
    ast.LtE: operator.le,
    ast.Gt: operator.gt,
    ast.GtE: operator.ge,
    ast.And: lambda a, b: a and b,
    ast.Or: lambda a, b: a or b,
    ast.Not: operator.not_,
}


def _safe_eval_node(node: ast.AST, slot_values: dict[str, Any]) -> Any:
    """
    Safely evaluate an AST node without using eval().
    Only allows comparison operators, boolean operators, and slot value lookups.
    """
    if isinstance(node, ast.Compare):
        left = _safe_eval_node(node.left, slot_values)
        for op, comparator in zip(node.ops, node.comparators):
            right = _safe_eval_node(comparator, slot_values)
            op_func = SAFE_OPERATORS.get(type(op))
            if op_func is None:
                raise ValueError(f"Unsupported operator: {type(op).__name__}")
            if not op_func(left, right):
                return False
            left = right
        return True

    elif isinstance(node, ast.BoolOp):
        op_func = SAFE_OPERATORS.get(type(node.op))
        if op_func is None:
            raise ValueError(f"Unsupported boolean operator: {type(node.op).__name__}")

        values = [_safe_eval_node(value, slot_values) for value in node.values]
        result = values[0]
        for value in values[1:]:
            result = op_func(result, value)
        return result

    elif isinstance(node, ast.UnaryOp):
        if isinstance(node.op, ast.Not):
            return not _safe_eval_node(node.operand, slot_values)
        raise ValueError(f"Unsupported unary operator: {type(node.op).__name__}")

    elif isinstance(node, ast.Constant):
        return node.value

    elif isinstance(node, ast.Name):
        # This represents a slot value lookup
        slot_name = node.id
        slot_data = slot_values.get(slot_name, {})
        if isinstance(slot_data, dict):
            value = slot_data.get("value", {}).get("interpretedValue", None)
        else:
            value = slot_data
        return value

    else:
        raise ValueError(f"Unsupported expression type: {type(node).__name__}")


def evaluate_lex_conditional_expression(
    expression: str, slot_values: dict[str, Any]
) -> bool:
    """
    Safely evaluate a Lex conditional expression without using eval().

    Supports:
    - Comparison operators: =, !=, <, <=, >, >=
    - Boolean operators: AND, OR, NOT
    - Slot value references: {slotName}

    Example: "{age} >= 18 AND {country} = USA"

    Args:
        expression: The Lex conditional expression string
        slot_values: Dictionary of slot values

    Returns:
        Boolean result of the expression evaluation

    Raises:
        ValueError: If the expression contains invalid syntax or unsupported operators
    """
    # Validate input - only allow safe characters
    if not re.match(r'^[a-zA-Z0-9_\s{}()=<>!&|"\'\-]+$', expression):
        raise ValueError("Expression contains invalid characters")

    # Normalize boolean operators
    expression = (
        expression.replace("AND", "and").replace("OR", "or").replace("NOT", "not")
    )

    # Replace slot references {slotName} with valid Python identifiers
    # Extract all slot names
    slot_pattern = r"\{([a-zA-Z0-9_]+)\}"
    expression = re.sub(slot_pattern, r"\1", expression)

    # Replace = with == for equality comparison
    # But be careful not to replace != or >= or <=
    expression = re.sub(r"(?<![!<>])=(?!=)", "==", expression)

    try:
        # Parse the expression into an AST
        tree = ast.parse(expression, mode="eval")

        # Safely evaluate the AST
        result = _safe_eval_node(tree.body, slot_values)

        return bool(result)

    except SyntaxError as e:
        raise ValueError(f"Invalid expression syntax: {e}")
    except Exception as e:
        raise ValueError(f"Error evaluating expression: {e}")
