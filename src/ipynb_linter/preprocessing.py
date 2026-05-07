def preprocess_jupyter_cell(source: str) -> str:
    """
    Convert common Jupyter/IPython syntax into valid Python so ast.parse()
    can analyze notebook cells without crashing.

    Handles:
    - %line_magics
    - !shell commands
    - %%cell_magics

    Examples:
        %matplotlib inline
        -> get_ipython().run_line_magic('matplotlib', 'inline')

        !pip install numpy
        -> get_ipython().system('pip install numpy')

        %%bash
        echo hello
        -> get_ipython().run_cell_magic('bash', '', 'echo hello')
    """

    def leading_indent(line: str) -> tuple[str, str]:
        stripped = line.lstrip()
        indent = line[: len(line) - len(stripped)]
        return indent, stripped

    def transform_line_magic(line: str) -> str:
        indent, stripped = leading_indent(line)

        body = stripped[1:]  # remove leading %
        parts = body.split(maxsplit=1)

        name = parts[0] if parts else ""
        arg = parts[1] if len(parts) > 1 else ""

        return f"{indent}get_ipython().run_line_magic({name!r}, {arg!r})"

    def transform_shell_escape(line: str) -> str:
        indent, stripped = leading_indent(line)

        command = stripped[1:]  # remove leading !

        return f"{indent}get_ipython().system({command!r})"

    def transform_cell_magic(lines: list[str]) -> str | None:
        if not lines:
            return None

        _, first = leading_indent(lines[0])

        if not first.startswith("%%"):
            return None

        body = first[2:]  # remove leading %%
        parts = body.split(maxsplit=1)

        name = parts[0] if parts else ""
        arg = parts[1] if len(parts) > 1 else ""
        cell_body = "\n".join(lines[1:])

        return f"get_ipython().run_cell_magic({name!r}, {arg!r}, {cell_body!r})"

    lines = source.splitlines()

    cell_magic = transform_cell_magic(lines)
    if cell_magic is not None:
        return cell_magic

    transformed: list[str] = []

    for line in lines:
        _, stripped = leading_indent(line)

        if stripped.startswith("%%"):
            # Defensive fallback for malformed/inline cell magic.
            # Proper cell magics are handled above when they appear on line 1.
            transformed.append(
                f"get_ipython().run_cell_magic({stripped[2:]!r}, '', '')"
            )
        elif stripped.startswith("%"):
            transformed.append(transform_line_magic(line))
        elif stripped.startswith("!"):
            transformed.append(transform_shell_escape(line))
        else:
            transformed.append(line)

    return "\n".join(transformed)