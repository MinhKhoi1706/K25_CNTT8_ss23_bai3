import os


def create_logs_folder(folder_name: str = "aviation_logs") -> None:
    print("----- KHỞI TẠO THƯ MỤC HỆ THỐNG -----")
    cwd = os.getcwd()
    path = os.path.join(cwd, folder_name)
    if os.path.exists(path):
        print("Thư mục đã tồn tại, bỏ qua bước khởi tạo")
        return
    print(
        f"[SYSTEM] Thư mục '{folder_name}' chưa tồn tại. Đang tiến hành khởi tạo...")
    try:
        os.mkdir(path)
        print("[SYSTEM] Tạo thư mục thành công!")
    except Exception as e:
        print(f"[SYSTEM] Không thể tạo thư mục: {e}")
