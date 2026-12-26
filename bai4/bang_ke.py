"""Bảng kê bưu phẩm trong ngày của Viettel Post."""


def make_offices():
    """Dữ liệu mẫu các bưu cục."""
    return [("Cầu Giấy", [("07:10", "VP1001"), ("08:40", "VP1004"), ("10:05", "VP1007")]),
            ("Hà Đông", [("07:10", "VP1002"), ("09:00", "VP1005")]),
            ("Long Biên", [("06:55", "VP1003"), ("08:40", "VP1006"), ("11:30", "VP1008")])]


def check_time(text):
    """Kiểm tra giờ nhận."""
    t = text.strip()
    if not (len(t) == 5 and t[2] == ":" and t[:2].isdigit() and t[3:].isdigit()) or int(t[3:]) > 59 \
            or not "06:00" <= t <= "21:00":
        raise ValueError("Giờ phải có dạng HH:MM từ 06:00 đến 21:00")
    return t


def add_parcel(offices, office_text, code, time_text):
    """Thêm bưu phẩm vào cuối bưu cục."""
    try:
        office_number = int(office_text.strip())
    except (ValueError, AttributeError):
        raise ValueError("Bưu cục phải từ 1 đến %d" % len(offices))

    if office_number < 1 or office_number > len(offices):
        raise ValueError("Bưu cục phải từ 1 đến %d" % len(offices))

    code = code.strip().upper()

    if len(code) != 6 or code[:2] != "VP" or not code[2:].isdigit():
        raise ValueError("Mã bưu phẩm phải có dạng VP và 4 chữ số")

    for _, parcels in offices:
        for _, old_code in parcels:
            if old_code.upper() == code:
                raise ValueError("Mã bưu phẩm đã có: %s" % code)

    time = check_time(time_text)
    office_name, parcels = offices[office_number - 1]

    if parcels and time < parcels[-1][0]:
        raise ValueError(
            "Giờ nhận không được sớm hơn bưu phẩm cuối của bưu cục (%s)"
            % parcels[-1][0]
        )

    parcels.append((time, code))
    return code, office_name


def merge_two(left, right):
    """Trộn hai danh sách đã được sắp xếp theo giờ."""
    result = []
    i = 0
    j = 0
    comparisons = 0

    while i < len(left) and j < len(right):
        comparisons += 1

        if left[i][0] <= right[j][0]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    while i < len(left):
        result.append(left[i])
        i += 1

    while j < len(right):
        result.append(right[j])
        j += 1

    return result, comparisons


def merge_all(offices):
    """Trộn lần lượt danh sách của tất cả bưu cục."""
    result = []
    total_comparisons = 0

    for _, parcels in offices:
        result, comparisons = merge_two(result, parcels)
        total_comparisons += comparisons

    return result, total_comparisons


def in_window(offices, start_text, end_text):
    """Lấy các bưu phẩm trong khung giờ, tính cả hai đầu."""
    start = check_time(start_text)
    end = check_time(end_text)

    if start > end:
        raise ValueError("Giờ bắt đầu không được muộn hơn giờ kết thúc")

    rows, _ = merge_all(offices)

    result = []
    for time, code in rows:
        if start <= time <= end:
            result.append((time, code))

    return result