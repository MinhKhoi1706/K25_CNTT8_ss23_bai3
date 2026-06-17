Project: Rikkei Aviation - Flight Schedule Management

Folder tree:

```
bai3/
  main.py
  README.md
  core/
    __init__.py
    manager.py
    logistics.py
  utils/
    __init__.py
    time_helper.py
    file_helper.py
```

Giải thích ngắn:
- `main.py` chỉ điều hướng menu và gọi các hàm từ các module khác.
- `core.manager` chứa dữ liệu `flights` và chức năng quản lý (kiểm tra trùng, thêm chuyến).
- `core.logistics` hiển thị lịch trình và tính toán hậu cần (dùng `math.ceil`).
- `utils.time_helper` tính ETA bằng `datetime`.
- `utils.file_helper` khởi tạo thư mục `aviation_logs` bằng `os`.

Vấn đề với `from math import *`:
- Việc dùng `from math import *` nhập tất cả tên vào namespace hiện tại, làm tăng khả năng xung đột tên (name collisions) nếu có biến hoặc hàm cùng tên trong module khác.
- Khó xác định nguồn của một hàm/biến khi đọc mã, giảm tính rõ ràng và bảo trì.
- Làm ô nhiễm namespace (namespace pollution) và có thể vô tình ghi đè các tên có sẵn.

Nên dùng `import math` hoặc `from math import ceil` để giữ namespace rõ ràng và tránh xung đột.
