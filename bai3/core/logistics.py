import math


def display_schedule_and_logistics(flight_list: list) -> None:
    print("----- DANH SÁCH CHUYẾN BAY & HẬU CẦN -----")
    if not flight_list:
        print("(Không có chuyến bay nào.)")
        return
    for idx, f in enumerate(flight_list, start=1):
        fid = f.get("flight_id", "")
        depart = f.get("depart_time", "")
        passengers = int(f.get("passengers", 0))
        water_boxes = math.ceil(passengers / 10)
        print(f"{idx}. Mã: {fid} | Khởi hành: {depart} | Số khách: {passengers} | Dự phòng: {water_boxes} thùng nước.")
