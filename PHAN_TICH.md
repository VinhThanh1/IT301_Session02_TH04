# Phân tích và thiết kế: bảng doanh số TGDĐ

## 1. Input / Output

| Chức năng            | Dữ liệu nhập (kiểu)                                                           | Kết quả in ra khi hợp lệ                                                                  | Thông báo trong các bẫy                                                                                                                    |
| -------------------- | ----------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------ |
| 1 (2 cách xem)       | Lựa chọn cách xem (chuỗi "1" hoặc "2")                                        | In danh sách nhân viên theo thứ tự gốc hoặc doanh số giảm dần, mỗi nhân viên có số thứ tự | Bảng rỗng: Chưa có nhân viên nào.; lựa chọn sai: Lựa chọn không hợp lệ.                                                                    |
| 2 (2 thao tác)       | Lựa chọn thao tác, mã nhân viên (chuỗi), doanh số mới (chuỗi số nguyên dương) | Cộng doanh số và in nhân viên đã cập nhật hoặc xóa nhân viên và in số nhân viên còn lại   | Không tìm thấy mã: Lỗi: Không có nhân viên <MÃ>; doanh số sai: Lỗi: Doanh số phải là số nguyên dương; lựa chọn sai: Lựa chọn không hợp lệ. |
| 3                    | Không cần nhập thêm                                                           | In nhân viên có doanh số cao nhất và thấp nhất                                            | Bảng rỗng: Chưa có nhân viên nào.                                                                                                          |
| 4 (2 thống kê)       | Lựa chọn thống kê; ngưỡng KPI (chuỗi số nguyên dương) nếu chọn đếm KPI        | In số nhân viên đạt KPI hoặc doanh số trung bình với một chữ số thập phân                 | Ngưỡng sai: Lỗi: Ngưỡng KPI phải là số nguyên dương; bảng rỗng: Chưa có nhân viên nào.; lựa chọn sai: Lựa chọn không hợp lệ.               |
| Menu chính, menu phụ | Lựa chọn menu (chuỗi)                                                         | Chuyển đến chức năng tương ứng hoặc thoát chương trình                                    | Menu chính: Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.; menu phụ: Lựa chọn không hợp lệ.                                          |

## 2. Luồng chương trình

Khởi tạo bảng doanh số bằng hàm make_staff()
Hiển thị menu chính và nhận lựa chọn từ người dùng
Nếu chọn 1, hiển thị menu phụ để xem bảng theo thứ tự gốc hoặc xếp hạng doanh số giảm dần
Nếu chọn 2, hiển thị menu phụ để cộng doanh số đơn mới hoặc xóa nhân viên nghỉ việc
Nếu chọn 3, tìm và in nhân viên có doanh số cao nhất và thấp nhất
Nếu chọn 4, hiển thị menu phụ để đếm nhân viên đạt KPI hoặc tính doanh số trung bình
Nếu chọn 5, in thông báo kết thúc và thoát chương trình
Nếu nhập lựa chọn không hợp lệ, in thông báo lỗi và quay lại menu tương ứng

## 3. Xếp hạng: sort() hay sorted()

sort() sắp xếp trực tiếp trên list ban đầu, làm thay đổi thứ tự nhân viên trong bảng doanh số
sorted() tạo ra một list mới đã được sắp xếp, không làm thay đổi bảng ban đầu
Bài làm chọn sorted() với khóa là doanh số giảm dần
Python sử dụng thuật toán sắp xếp ổn định, vì vậy nhân viên có doanh số bằng nhau vẫn giữ thứ tự xuất hiện ban đầu

## 4. Cao nhất và thấp nhất trong một lượt

| Cách                      | Big-O thời gian | Bộ nhớ phụ |
| ------------------------- | --------------- | ---------- |
| Một lượt duyệt            | O(n)            | O(1)       |
| Sắp xếp rồi lấy đầu, cuối | O(n log n)      | O(n)       |

Một lượt duyệt: Khởi tạo nhân viên đầu tiên làm cao nhất và thấp nhất, sau đó duyệt các nhân viên còn lại để cập nhật kết quả. Mỗi nhân viên chỉ được xét một lần
Sắp xếp rồi lấy đầu, cuối: Phải sắp xếp toàn bộ danh sách trước khi lấy nhân viên có doanh số cao nhất và thấp nhất, tốn nhiều thời gian hơn
Khi doanh số bằng nhau, giữ nhân viên xuất hiện trước trong bảng bằng cách chỉ cập nhật khi tìm thấy doanh số lớn hơn hoặc nhỏ hơn nghiêm ngặt
Độ phức tạp thời gian: O(n log n)
Bộ nhớ phụ: O(n) vì cần tạo list mới chứa kết quả sắp xếp
