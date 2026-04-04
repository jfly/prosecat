from pathlib import Path

import tree_sitter_python
import typer
from tree_sitter import Language, Parser, Point, Query, QueryCursor

app = typer.Typer()


class TextBuffer:
    def __init__(self, contents: str):
        self._contents = contents
        self._line_indices = [0]
        for i, ch in enumerate(self._contents):
            if ch == "\n":
                self._line_indices.append(i + 1)

    def bytes(self) -> bytes:
        return bytes(self._contents, "utf8")

    def point_to_index(self, p: Point) -> int:
        start_of_line_index = self._line_indices[p.row]
        return start_of_line_index + p.column

    def range(self, start: Point, end: Point) -> str:
        start_index = self.point_to_index(start)
        end_index = self.point_to_index(end)
        return self._contents[start_index:end_index]


@app.command()
def main(file: typer.FileText):
    path = Path(file.name)
    suffix = path.suffix

    language = {
        ".py": Language(tree_sitter_python.language()),
    }[suffix]

    parser = Parser(language)

    query = Query(language, "(comment) @comment")

    buffer = TextBuffer(file.read())
    tree = parser.parse(buffer.bytes())

    query_cursor = QueryCursor(query)
    captures = query_cursor.captures(tree.root_node)
    current_row = 0
    for capture in captures.get("comment", []):
        while current_row < capture.start_point.row:
            print()
            current_row += 1

        assert capture.start_point.row == current_row
        print(buffer.range(capture.start_point, capture.end_point))
        current_row += 1


if __name__ == "__main__":  # pragma: no cover
    app()
