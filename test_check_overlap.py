from datetime import datetime

from booking import check_overlap


def _at(hour, minute=0):
    return datetime(2026, 10, 15, hour, minute)


def test_no_overlap_when_new_booking_is_after_old():
    # 完全无重叠：新预约在旧预约结束之后，不应返回任何冲突
    old = (_at(10), _at(11))
    result = check_overlap(_at(12), _at(13), [old])
    assert result == []


def test_partial_overlap():
    # 部分重叠：新预约从旧预约中间开始，应返回这段旧预约
    old = (_at(10), _at(11))
    result = check_overlap(_at(10, 30), _at(11, 30), [old])
    assert result == [old]


def test_new_booking_fully_contains_old():
    # 新预约完全包含旧预约：新区间盖住整段旧预约，应返回这段旧预约
    old = (_at(10), _at(11))
    result = check_overlap(_at(9), _at(12), [old])
    assert result == [old]


def test_old_booking_fully_contains_new():
    # 旧预约完全包含新预约：新区间落在旧预约内部，应返回这段旧预约
    old = (_at(10), _at(12))
    result = check_overlap(_at(10, 30), _at(11, 30), [old])
    assert result == [old]


def test_adjacent_bookings_do_not_overlap():
    # 首尾相接：10:00–11:00 与 11:00–12:00 只在端点相遇，期望返回空列表
    old = (_at(10), _at(11))
    result = check_overlap(_at(11), _at(12), [old])
    assert result == []
