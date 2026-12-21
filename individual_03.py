from typing import Generator, Optional
def fibonacci(count: int) -> Generator[Optional[int], None, None]:
    if not isinstance(count, int) or isinstance(count, bool) or count < 0:
        yield None
        return
    a, b = 0, 1
    for _ in range(count):
        yield a
        a, b = b, a + b
def main() -> None:
    assert list(fibonacci(6)) == [0, 1, 1, 2, 3, 5]
    assert list(fibonacci(0)) == []
    assert list(fibonacci(1)) == [0]
    assert list(fibonacci(-1)) == [None]
    assert list(fibonacci(True)) == [None]
    assert list(fibonacci(3.5)) == [None]  # type: ignore
    assert list(fibonacci("6")) == [None]  # type: ignore
    print("Все проверки пройдены успешно.")
if __name__ == "__main__":
    main()