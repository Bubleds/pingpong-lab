from datetime import datetime

def check_booking_conflict(new_start, new_end, existing_bookings):
    """
    检查新的预约时间段是否与已有预约列表冲突
    :param new_start: 新预约开始时间 (datetime)
    :param new_end: 新预约结束时间 (datetime)
    :param existing_bookings: 已有预约列表, 格式为 [(start, end), ...]
    :return: 冲突的预约元组列表, 如果没有冲突返回空列表
    """
    conflicts = []
    for booking in existing_bookings:
        old_start, old_end = booking
        # 逻辑：如果新预约的开始时间早于旧预约的结束时间，且新预约的结束时间晚于旧预约的开始时间，则冲突
        if new_start < old_end and new_end > old_start:
            conflicts.append(booking)
    return conflicts


def check_overlap(new_start, new_end, existing):
    """返回与 [new_start, new_end) 重叠的已有预约。首尾相接不算重叠。"""
    return [
        (old_start, old_end)
        for old_start, old_end in existing
        if new_start < old_end and new_end > old_start
    ]


if __name__ == "__main__":
    # 随便写两个测试数据看看
    old_booking = (datetime(2026, 10, 15, 10, 0), datetime(2026, 10, 15, 11, 0))
    print(check_booking_conflict(
        datetime(2026, 10, 15, 10, 30), 
        datetime(2026, 10, 15, 11, 30), 
        [old_booking]
    ))
    print("--- 测试首尾相接的情况 ---")
    old = (datetime(2026, 10, 15, 10, 0), datetime(2026, 10, 15, 11, 0))
    # 新预约从 11:00 开始，按照规则，首尾相接不算重叠，应该返回空列表 []
    result = check_overlap(datetime(2026, 10, 15, 11, 0), datetime(2026, 10, 15, 12, 0), [old])
    print(f"冲突结果: {result}") 