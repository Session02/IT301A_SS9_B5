import pytest

from chong_phieu import SlipStack


def make(*codes):
    stack = SlipStack()
    for code in codes:
        stack.push(code)
    return stack


def test_pop_lifo_va_size():
    s = make("PX01", "PX02", "PX03")
    assert [s.pop(), s.pop()] == ["PX03", "PX02"]
    assert s.size() == 1 and s.peek() == "PX01"


def test_mot_phieu_va_rong():
    s = make("PX01")
    assert s.pop() == "PX01"
    assert s.is_empty() and s.size() == 0 and s.head is None
    with pytest.raises(IndexError, match="ngăn xếp rỗng"):
        s.pop()
    with pytest.raises(IndexError, match="ngăn xếp rỗng"):
        s.peek()


def test_push_sau_khi_pop_het():
    s = make("PX01", "PX02")
    s.pop()
    s.pop()
    s.push("PX09")
    assert s.peek() == "PX09" and s.size() == 1 and not s.is_empty()


def test_peek_khong_lay_phieu():
    s = make("PX01", "PX02")
    assert s.peek() == "PX02" and s.peek() == "PX02" and s.size() == 2
