"""AST guard verifying that no module under Math/ imports stdlib math."""
import ast
from pathlib import Path
import sys
from typing import List, Tuple


def find_math_imports(root: Path) -> List[Tuple[Path, int, str]]:
    """
    Walk all Python files under ``root`` and report stdlib ``math`` imports.

    Parameters:
    root (Path): Directory to scan recursively.

    Returns:
    List[Tuple[Path, int, str]]: List of (file_path, line_no, statement).
    """
    violations: List[Tuple[Path, int, str]] = []
    for py_file in sorted(root.rglob("*.py")):
        source = py_file.read_text(encoding="utf-8")
        tree = ast.parse(source, filename=str(py_file))
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                for alias in node.names:
                    if alias.name == "math":
                        violations.append(
                            (py_file, node.lineno, "import math")
                        )
            elif isinstance(node, ast.ImportFrom):
                if node.module == "math" and node.level == 0:
                    violations.append(
                        (py_file, node.lineno, "from math import ...")
                    )
    return violations


def main() -> int:
    """
    Run the stdlib math import check on the Math/ package.

    Returns:
    int: 0 if clean, 1 if any violations are found.
    """
    math_dir = Path(__file__).resolve().parent.parent / "Math"
    violations = find_math_imports(math_dir)
    if violations:
        for file_path, lineno, stmt in violations:
            print(f"{file_path}:{lineno}: prohibited `{stmt}`")
        return 1
    print("OK: 0 stdlib `math` imports found in Math/.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
