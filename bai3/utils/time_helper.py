from datetime import datetime, timedelta


def calculate_eta(flight_list: list, flight_id: str) -> None:
    if not flight_id:
        print("Vui lòng nhập mã chuyến bay hợp lệ.")
        return
    norm = flight_id.strip().upper()
    flight = None
    for f in flight_list:
        if f.get("flight_id", "").strip().upper() == norm:
            flight = f
            break

    if not flight:
        print(f"Không tìm thấy chuyến bay {norm}.")
        return

    depart_str = flight.get("depart_time", "")
    duration = int(flight.get("duration_min", 0))
    try:
        depart_dt = datetime.strptime(depart_str, "%Y-%m-%d %H:%M:%S")
    except ValueError:
        print("Dữ liệu thời gian khởi hành không hợp lệ.")
        return

    eta = depart_dt + timedelta(minutes=duration)
    print(f"-> Chuyến bay {norm} cất cánh lúc: {depart_str}")
    print(
        f"-> Thời gian hạ cánh dự kiến (ETA): {eta.strftime('%Y-%m-%d %H:%M:%S')}")
