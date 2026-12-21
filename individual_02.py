from functools import wraps
import re
from typing import Callable, Optional
TRANSLIT_MAP = {
    "а": "a", "б": "b", "в": "v", "г": "g", "д": "d", "е": "e", "ё": "yo",
    "ж": "zh", "з": "z", "и": "i", "й": "y", "к": "k", "л": "l", "м": "m",
    "н": "n", "о": "o", "п": "p", "р": "r", "с": "s", "т": "t", "у": "u",
    "ф": "f", "х": "kh", "ц": "ts", "ч": "ch", "ш": "sh", "щ": "shch",
    "ъ": "", "ы": "y", "ь": "", "э": "e", "ю": "yu", "я": "ya",
}
REPLACE_TO_HYPHEN = set("! ?:;.,_")
def collapse_hyphens(func: Callable[..., Optional[str]]) -> Callable[..., Optional[str]]:
    @wraps(func)
    def wrapper(*args: object, **kwargs: object) -> Optional[str]:
        result = func(*args, **kwargs)
        if result is None:
            return None
        return re.sub(r"-+", "-", result)
    return wrapper
@collapse_hyphens
def to_lat(text: str) -> Optional[str]:
    """Транслитерирует текст и заменяет знаки препинания на дефисы."""
    if not isinstance(text, str):
        return None
    chars = []
    for ch in text.lower():
        if ch in TRANSLIT_MAP:
            chars.append(TRANSLIT_MAP[ch])
        elif ch in REPLACE_TO_HYPHEN:
            chars.append("-")
        else:
            chars.append(ch)
    return "".join(chars)
def main() -> None:
    assert to_lat.__name__ == "to_lat"
    assert to_lat.__doc__ == "Транслитерирует текст и заменяет знаки препинания на дефисы."
    res_pos = to_lat("Привет, мир!!!")
    assert isinstance(res_pos, str)
    assert res_pos == "privet-mir-"
    assert to_lat(text="...Тест__123??") == "-test-123-"
    assert to_lat("") == ""
    assert to_lat("---") == "-"
    assert to_lat(123) is None  # type: ignore
    events: list[str] = []
    @collapse_hyphens
    def tracked_fn(s: str) -> Optional[str]:
        events.append(s)
        return s
    assert tracked_fn("--a---b--") == "-a-b-"
    assert len(events) == 1
    print("Все проверки пройдены успешно.")
if __name__ == "__main__":
    main()