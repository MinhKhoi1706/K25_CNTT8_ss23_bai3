# Entry point: menu loop only
from core import manager, logistics
from utils import time_helper, file_helper


def main():
    while True:
        print("===== HỆ THỐNG ĐIỀU HÀNH BAY RIKKEI AVIATION =====")
        print("1. Hiển thị lịch trình và Thống kê hậu cần")
        print("2. Tiếp nhận chuyến bay mới")
        print("3. Tính thời gian hạ cánh dự kiến (ETA)")
        print("4. Khởi tạo thư mục lưu trữ log hệ thống")
        print("5. Thoát chương trình")
        print("==================================================")
        choice = input("Nhập lựa chọn của bạn: ")
        try:
            opt = int(choice)
        except ValueError:
            print("Lựa chọn không hợp lệ. Vui lòng nhập số từ 1 đến 5.")
            continue

        if opt == 1:
            logistics.display_schedule_and_logistics(manager.flights)
        elif opt == 2:
            print("----- TIẾP NHẬN CHUYẾN BAY MỚI -----")
            fid = input("Nhập mã chuyến bay: ")
            if manager.check_duplicate_id(fid, manager.flights):
                print("Mã chuyến bay đã tồn tại, không thể thêm.")
                continue
            try:
                pax_raw = input("Nhập số lượng hành khách: ")
                passengers = int(pax_raw)
                depart_time = input(
                    "Nhập thời gian cất cánh (YYYY-MM-DD HH:MM:SS): ")
                duration_raw = input("Nhập số phút bay: ")
                duration_min = int(duration_raw)
                # add_flight will raise ValueError for bad datetime
                added = manager.add_flight(
                    fid, passengers, depart_time, duration_min, manager.flights)
                if added:
                    print(
                        f">> Thêm chuyến bay {fid.strip().upper()} thành công!")
                else:
                    print("Không thể thêm chuyến bay. Mã có thể đã tồn tại.")
            except ValueError:
                print(
                    "Sai định dạng thời gian! Vui lòng nhập đúng chuẩn YYYY-MM-DD HH:MM:SS")
        elif opt == 3:
            print("----- TÍNH TOÁN THỜI GIAN HẠ CÁNH (ETA) -----")
            fid = input("Nhập mã chuyến bay cần tính: ")
            time_helper.calculate_eta(manager.flights, fid)
        elif opt == 4:
            file_helper.create_logs_folder()
        elif opt == 5:
            print("Cảm ơn kỹ sư đã sử dụng hệ thống!")
            break
        else:
            print("Lựa chọn không hợp lệ. Vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
