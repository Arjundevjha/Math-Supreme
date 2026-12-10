"""Safe propositional logic parser, evaluator, and truth table generator."""
from collections.abc import Mapping
from typing import Any, Callable, Dict, List, Optional, Sequence, Set, Tuple

MAX_EXPRESSION_LENGTH = 1000
MAX_VARIABLES = 12
MAX_PARSE_DEPTH = 200

_MULTI_OPS: Tuple[Tuple[str, str], ...] = (
    ("<->", "IFF"),
    ("->", "IMP"),
    ("=>", "IMP"),
    ("&&", "AND"),
    ("||", "OR"),
)

_SINGLE_TOKENS: Dict[str, str] = {
    "(": "LPAREN",
    ")": "RPAREN",
    "~": "NOT",
    "!": "NOT",
    "¬": "NOT",
    "&": "AND",
    "∧": "AND",
    "|": "OR",
    "∨": "OR",
    "^": "XOR",
    "⊕": "XOR",
    "→": "IMP",
    "↔": "IFF",
    "1": "TRUE",
    "0": "FALSE",
}

_KEYWORDS: Dict[str, str] = {
    "not": "NOT",
    "and": "AND",
    "or": "OR",
    "xor": "XOR",
    "implies": "IMP",
    "iff": "IFF",
    "true": "TRUE",
    "false": "FALSE",
}

_BINOP_EVAL: Dict[str, Callable[[bool, bool], bool]] = {
    "AND": lambda a, b: a and b,
    "OR": lambda a, b: a or b,
    "XOR": lambda a, b: a != b,
    "IMP": lambda a, b: (not a) or b,
    "IFF": lambda a, b: a == b,
}


def _tokenize(expression: str) -> List[Tuple[str, str]]:
    """Tokenize a propositional logic string into (kind, lexeme) pairs."""
    if not isinstance(expression, str):
        raise TypeError("expression must be a string.")
    if len(expression) > MAX_EXPRESSION_LENGTH:
        raise ValueError(
            f"expression exceeds max length of {MAX_EXPRESSION_LENGTH}."
        )
    if not expression.strip():
        raise ValueError("expression must not be empty.")

    tokens: List[Tuple[str, str]] = []
    idx = 0
    length = len(expression)
    while idx < length:
        ch = expression[idx]
        if ch.isspace():
            idx += 1
            continue

        matched_multi = False
        for sym, kind in _MULTI_OPS:
            if expression.startswith(sym, idx):
                tokens.append((kind, sym))
                idx += len(sym)
                matched_multi = True
                break
        if matched_multi:
            continue

        if ch in _SINGLE_TOKENS:
            tokens.append((_SINGLE_TOKENS[ch], ch))
            idx += 1
            continue

        if ch.isalpha() or ch == "_":
            end = idx + 1
            while end < length and (
                expression[end].isalnum() or expression[end] == "_"
            ):
                end += 1
            ident = expression[idx:end]
            tokens.append((_classify_identifier(ident), ident))
            idx = end
            continue

        raise ValueError(f"Unexpected character in expression: {ch!r}")
    return tokens


def _classify_identifier(ident: str) -> str:
    """Map an identifier token to a constant, operator keyword, or VAR."""
    if ident == "T":
        return "TRUE"
    if ident == "F":
        return "FALSE"
    lowered = ident.lower()
    if lowered in _KEYWORDS:
        return _KEYWORDS[lowered]
    return "VAR"


class _LogicParser:
    """Recursive-descent parser for propositional logic expressions."""

    def __init__(self, tokens: List[Tuple[str, str]]) -> None:
        self._tokens = tokens
        self._pos = 0
        self._depth = 0

    def is_at_end(self) -> bool:
        """Return True if all tokens have been consumed."""
        return self._pos >= len(self._tokens)

    def parse(self) -> Tuple[Any, ...]:
        """Parse tokens into an immutable AST tuple."""
        node = self._parse_iff()
        if not self.is_at_end():
            unexpected = self._tokens[self._pos][1]
            raise ValueError(f"Unexpected token {unexpected!r} in expression.")
        return node

    def _peek_kind(self) -> Optional[str]:
        """Return current token kind or None at end of input."""
        if self.is_at_end():
            return None
        return self._tokens[self._pos][0]

    def _consume(self) -> Tuple[str, str]:
        """Advance cursor and return the consumed token."""
        token = self._tokens[self._pos]
        self._pos += 1
        return token

    def _parse_left_assoc(
        self, op_kind: str, sub_parser: Callable[[], Tuple[Any, ...]]
    ) -> Tuple[Any, ...]:
        """Parse left-associative binary operators of a single precedence."""
        node = sub_parser()
        while self._peek_kind() == op_kind:
            self._consume()
            right = sub_parser()
            node = ("BINOP", op_kind, node, right)
        return node

    def _parse_iff(self) -> Tuple[Any, ...]:
        return self._parse_left_assoc("IFF", self._parse_imp)

    def _parse_imp(self) -> Tuple[Any, ...]:
        left = self._parse_xor()
        if self._peek_kind() == "IMP":
            self._consume()
            right = self._parse_imp()
            return ("BINOP", "IMP", left, right)
        return left

    def _parse_xor(self) -> Tuple[Any, ...]:
        return self._parse_left_assoc("XOR", self._parse_or)

    def _parse_or(self) -> Tuple[Any, ...]:
        return self._parse_left_assoc("OR", self._parse_and)

    def _parse_and(self) -> Tuple[Any, ...]:
        return self._parse_left_assoc("AND", self._parse_not)

    def _parse_not(self) -> Tuple[Any, ...]:
        negations = 0
        while self._peek_kind() == "NOT":
            self._consume()
            negations += 1
            if negations > MAX_PARSE_DEPTH:
                raise ValueError("Expression nesting exceeds depth limit.")
        node = self._parse_primary()
        for _ in range(negations):
            node = ("NOT", node)
        return node

    def _parse_primary(self) -> Tuple[Any, ...]:
        kind = self._peek_kind()
        if kind is None:
            raise ValueError("Unexpected end of expression.")
        if kind == "LPAREN":
            self._consume()
            self._depth += 1
            if self._depth > MAX_PARSE_DEPTH:
                raise ValueError("Parenthesis nesting exceeds depth limit.")
            inner = self._parse_iff()
            self._depth -= 1
            if self._peek_kind() != "RPAREN":
                raise ValueError("Unmatched opening parenthesis in expression.")
            self._consume()
            return inner
        if kind in ("TRUE", "FALSE"):
            self._consume()
            return ("CONST", kind == "TRUE")
        if kind == "VAR":
            _, name = self._consume()
            return ("VAR", name)
        _, lexeme = self._consume()
        raise ValueError(f"Unexpected token {lexeme!r} in expression.")


def parse_formula(expression: str) -> Tuple[Tuple[Any, ...], List[str]]:
    """
    Parse ``expression`` into an AST and sorted list of variable names.

    Parameters:
    expression (str): Propositional logic expression string.

    Returns:
    Tuple[Tuple[Any, ...], List[str]]: ``(ast, sorted_variable_names)``.
    """
    tokens = _tokenize(expression)
    ast = _LogicParser(tokens).parse()
    found: Set[str] = {lex for kind, lex in tokens if kind == "VAR"}
    return ast, sorted(found)


def evaluate_ast(
    node: Tuple[Any, ...], assignment: Mapping[str, bool]
) -> bool:
    """Evaluate a parsed logic AST against a boolean variable mapping."""
    tag = node[0]
    if tag == "CONST":
        return bool(node[1])
    if tag == "VAR":
        return bool(assignment[node[1]])
    if tag == "NOT":
        return not evaluate_ast(node[1], assignment)
    return _BINOP_EVAL[node[1]](
        evaluate_ast(node[2], assignment),
        evaluate_ast(node[3], assignment),
    )


def _validate_var_names(variables: Sequence[str], max_vars: int) -> List[str]:
    """Validate an explicit sequence of unique non-empty variable names."""
    if not isinstance(variables, (list, tuple)):
        raise TypeError("variables must be a list or tuple of strings.")
    if len(variables) > max_vars:
        raise ValueError(f"Maximum of {max_vars} variables supported.")
    cleaned: List[str] = []
    for var in variables:
        if not isinstance(var, str) or not var.strip():
            raise ValueError("Each variable name must be a non-empty string.")
        cleaned.append(var)
    if len(set(cleaned)) != len(cleaned):
        raise ValueError("Variable names must be unique.")
    return cleaned


def extract_variables(expression: str) -> List[str]:
    """
    Extract sorted unique propositional variable names from ``expression``.

    Parameters:
    expression (str): Propositional formula string.

    Returns:
    List[str]: Sorted list of unique variable identifiers.

    Examples:
    >>> extract_variables("Q | (P & ~R) -> True")
    ['P', 'Q', 'R']
    """
    _, variables = parse_formula(expression)
    return variables


def evaluate_expression(
    expression: str, assignment: Mapping[str, bool]
) -> bool:
    """
    Safely evaluate a propositional logic expression for ``assignment``.

    Parameters:
    expression (str): Propositional formula using ``~``, ``&``, ``|``,
        ``^``, ``->``, ``<->`` (or word/Unicode equivalents).
    assignment (Mapping[str, bool]): Mapping from variable names to booleans.

    Returns:
    bool: Truth value under ``assignment``.

    Examples:
    >>> evaluate_expression("P -> Q", {"P": True, "Q": False})
    False
    """
    if not isinstance(assignment, Mapping):
        raise TypeError("assignment must be a mapping of str to bool.")
    for key, val in assignment.items():
        if not isinstance(key, str) or not key.strip():
            raise TypeError("assignment keys must be non-empty strings.")
        if not isinstance(val, bool):
            raise TypeError(f"assignment[{key!r}] must be a strict bool.")

    ast, used_vars = parse_formula(expression)
    missing = [var for var in used_vars if var not in assignment]
    if missing:
        raise ValueError(
            f"Missing variable(s) in assignment: {', '.join(missing)}."
        )
    return evaluate_ast(ast, assignment)


def generate_truth_table(
    expression: str, variables: Optional[Sequence[str]] = None
) -> List[Dict[str, bool]]:
    """
    Generate all rows of the truth table for a propositional formula.

    Parameters:
    expression (str): Propositional formula string.
    variables (Optional[Sequence[str]]): Optional explicit variable column
        order. Defaults to sorted extracted variables.

    Returns:
    List[Dict[str, bool]]: Rows mapping each variable and ``'result'`` to bool.

    Examples:
    >>> [r["result"] for r in generate_truth_table("P -> Q")]
    [True, True, False, True]
    """
    ast, extracted = parse_formula(expression)
    if variables is None:
        ordered_vars = extracted
    else:
        ordered_vars = _validate_var_names(variables, MAX_VARIABLES)
        missing = [var for var in extracted if var not in ordered_vars]
        if missing:
            raise ValueError(
                f"variables is missing formula var(s): {', '.join(missing)}."
            )

    if len(ordered_vars) > MAX_VARIABLES:
        raise ValueError(f"Maximum of {MAX_VARIABLES} variables supported.")

    n_vars = len(ordered_vars)
    rows: List[Dict[str, bool]] = []
    for mask in range(1 << n_vars):
        values = [
            bool((mask >> (n_vars - 1 - idx)) & 1) for idx in range(n_vars)
        ]
        assignment = dict(zip(ordered_vars, values))
        assignment["result"] = evaluate_ast(ast, assignment)
        rows.append(assignment)
    return rows


def generate_callable_truth_table(
    variables: Sequence[str], expr_func: Callable[..., bool]
) -> List[Dict[str, bool]]:
    """
    Generate all rows of a truth table for a boolean Python callable.

    Parameters:
    variables (Sequence[str]): 1 to 12 unique variable names.
    expr_func (Callable[..., bool]): Callable accepting ``len(variables)`` args.

    Returns:
    List[Dict[str, bool]]: List of row dictionaries with ``'result'``.

    Examples:
    >>> [r["result"] for r in generate_callable_truth_table(["A"], lambda a: not a)]
    [True, False]
    """
    ordered_vars = _validate_var_names(variables, MAX_VARIABLES)
    if not ordered_vars:
        raise ValueError("variables must not be empty.")
    if not callable(expr_func):
        raise TypeError("expr_func must be callable.")

    n_vars = len(ordered_vars)
    rows: List[Dict[str, bool]] = []
    for mask in range(1 << n_vars):
        values = [
            bool((mask >> (n_vars - 1 - idx)) & 1) for idx in range(n_vars)
        ]
        row = dict(zip(ordered_vars, values))
        row["result"] = bool(expr_func(*values))
        rows.append(row)
    return rows


def format_truth_table(
    expression: str, variables: Optional[Sequence[str]] = None
) -> str:
    """
    Format a formula's truth table as an ASCII binary table.

    Parameters:
    expression (str): Propositional formula string.
    variables (Optional[Sequence[str]]): Optional explicit variable columns.

    Returns:
    str: Formatted truth table string.

    Examples:
    >>> "P | result" in format_truth_table("P")
    True
    """
    rows = generate_truth_table(expression, variables=variables)
    headers = [key for key in rows[0] if key != "result"] + ["result"]
    lines = [" | ".join(headers), " | ".join("-" * len(h) for h in headers)]
    for row in rows:
        lines.append(
            " | ".join(str(int(row[h])).ljust(len(h)) for h in headers)
        )
    return "\n".join(lines)
