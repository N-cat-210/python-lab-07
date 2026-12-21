import html
from typing import Callable, Optional
def make_list_renderer(tag: str = "ol") -> Optional[Callable[[list[str]], Optional[str]]]:
    if not isinstance(tag, str) or tag not in ("ol", "ul"):
        return None
    def render(items: list[str]) -> Optional[str]:
        if not isinstance(items, list):
            return None
        lines = [f"<{tag}>"]
        for item in items:
            if not isinstance(item, str):
                return None
            lines.append(f"<li>{html.escape(item)}</li>")
        lines.append(f"</{tag}>")
        return "\n".join(lines)
    return render
def main() -> None:
    ol_renderer = make_list_renderer("ol")
    ul_renderer = make_list_renderer("ul")
    bad_renderer = make_list_renderer("div")
    assert bad_renderer is None
    assert ol_renderer is not None
    assert ul_renderer is not None
    assert ol_renderer(["Первый", "Второй"]) == "<ol>\n<li>Первый</li>\n<li>Второй</li>\n</ol>"
    assert ul_renderer(["Пункт А", "Пункт Б"]) == "<ul>\n<li>Пункт А</li>\n<li>Пункт Б</li>\n</ul>"
    assert ol_renderer([]) == "<ol>\n</ol>"
    assert ul_renderer(["<script>alert('x')</script>"]) == "<ul>\n<li>&lt;script&gt;alert(&#x27;x&#x27;)&lt;/script&gt;</li>\n</ul>"
    assert ol_renderer("не список") is None
    assert ul_renderer(["ok", 123]) is None
    assert make_list_renderer(123) is None
    print("Все проверки пройдены успешно.")
if __name__ == "__main__":
    main()