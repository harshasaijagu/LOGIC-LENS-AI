import re


def _quote_trailing_node_content(pattern: str, line: str) -> str:
    match = re.search(pattern, line)
    if not match:
        return line
    node_content = match.group(1)
    return line.replace(node_content, f'"{node_content}"', 1)


def normalize_mermaid(mermaid: str) -> str:
    normalized_lines = []
    for line in mermaid.splitlines():
        stripped_line = line.strip()
        if stripped_line.endswith("LR"):
            line = line[:-2] + "TD"
        line = _quote_trailing_node_content(r"\{(.*?)\}$", line)
        line = _quote_trailing_node_content(r"\((.*?)\)$", line)
        line = _quote_trailing_node_content(r"\[(.*?)\]$", line)
        normalized_lines.append(line)
    return "\n".join(normalized_lines)
