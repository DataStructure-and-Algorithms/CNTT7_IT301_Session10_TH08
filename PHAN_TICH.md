# Phân tích và thiết kế: công thức khuyến mãi Haravan

## 1. Input / Output

| Chức năng | Input | Output khi hợp lệ | Xử lý lỗi / edge case |
|---|---|---|---|
| Xem giá | Không | Công thức hiện hành và giá gốc → giá khuyến mãi của ba sản phẩm | Công thức đang lưu luôn được tính bằng evaluator hậu tố. |
| Đổi công thức | Chuỗi hậu tố | Áp dụng công thức đã chuẩn hóa khoảng trắng | Chỉ lưu sau khi tính được cho mọi sản phẩm và mọi giá đều không âm. Công thức lỗi báo đúng lỗi evaluator; giá âm báo `Giá sau khuyến mãi của <mã> bị âm`; công thức cũ được giữ nguyên. |
| Thử công thức | Chọn evaluator 1/2, công thức, giá gốc nguyên không âm | Kết quả định dạng tiền tệ | Chọn evaluator sai báo `Lựa chọn không hợp lệ.`; giá gốc không phải số không âm báo lỗi; công thức sai báo lỗi evaluator. |
| Đo | Không; n = 1.000, 2.000, 4.000 | Bảng thời gian hai evaluator (ms) | Không đổi công thức cửa hàng. |
| Thoát | Chọn 5 | `Đã lưu công thức. Tạm biệt!` | Menu chính ngoài 1–5 báo lựa chọn không hợp lệ và tiếp tục. |

Các lỗi biểu thức đều là `Biểu thức không hợp lệ`: chuỗi rỗng, toán tử `%`, số âm viết liền, thiếu hoặc thừa toán hạng. Phép chia cho 0 báo `Không chia được cho 0` nếu evaluator gặp phép chia đó trong thứ tự tính. `1 0 / +` vì vậy báo chia cho 0 trước khi phát hiện thiếu toán hạng của `+`; `1 + 0 /` báo biểu thức không hợp lệ ngay tại `+`.

## 2. Luồng chương trình

Menu tạo một `Shop` với công thức ban đầu `gia`. Xem giá duyệt các sản phẩm và áp công thức. Đổi công thức chuẩn hóa chuỗi, thử tính lần lượt trên từng giá; chỉ cập nhật trạng thái sau khi mọi phép tính thành công và không âm. Thử công thức dùng evaluator do người dùng chọn mà không thay đổi cửa hàng. Đo chạy hai evaluator với cùng công thức và giá. Các hàm nghiệp vụ không đọc/in; `main.py` đảm nhiệm giao tiếp và bắt `ValueError` để chương trình không dừng.

## 3. Hai giải pháp

### Giải pháp 1: rút gọn danh sách lặp lại

Tách công thức thành các token. Mỗi lượt tìm toán tử trái nhất, lấy hai toán hạng liền trước theo đúng thứ tự trái/phải, tính kết quả rồi thay ba phần tử bằng một kết quả. Nếu toán tử thiếu hai toán hạng hoặc cuối cùng còn nhiều hơn một giá trị, công thức không hợp lệ.

Ví dụ `gia 3 + 2 * 1 - 4 /`, với `gia = 1.000`: `1000 3 + 2 * 1 - 4 /` → `1003 2 * 1 - 4 /` → `2006 1 - 4 /` → `2005 4 /` → `501`. Mã giả: tokenize; trong khi còn toán tử, xác thực hai toán hạng, áp toán tử, thay đoạn ba token; xác thực còn đúng một số và trả số đó.

Với n token, tìm kiếm và thay đoạn trong list có thể duyệt/dịch O(n) mỗi lượt; tối đa O(n) lượt nên thời gian O(n²), bộ nhớ phụ O(n).

### Giải pháp 2: ngăn xếp

Đọc token từ trái sang phải. Số được push. Khi gặp toán tử, pop toán hạng phải rồi toán hạng trái, tính `trái op phải` và push kết quả. Thiếu toán hạng báo lỗi tại toán tử đó; cuối cùng stack phải có đúng một số.

Chạy tay với cùng ví dụ: push 1000, push 3, `+` → 1003; push 2, `*` → 2006; push 1, `-` → 2005; push 4, `/` → 501. Mã giả: tokenize; duyệt từng token, push số; với toán tử kiểm tra stack có hai số, pop phải/trái, áp và push; cuối cùng xác thực stack có một phần tử.

Mỗi token được duyệt và push/pop một số lần hằng định: O(n) thời gian và O(n) bộ nhớ phụ.

## 4. So sánh

| Tiêu chí | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| Tốc độ | O(n²); mỗi toán tử tìm và thay trong list | O(n); một lượt qua token |
| Bộ nhớ phụ | O(n), danh sách token bị thay đổi | O(n), ngăn xếp giá trị |
| Độ dễ đọc | Ý tưởng thay biểu thức dễ hình dung nhưng thao tác list rắc rối | Quy tắc hậu tố khớp trực tiếp với push/pop |
| Dễ bảo trì | Cần cẩn thận chỉ số khi thay đoạn | Luồng xử lý ngắn, lỗi thiếu toán hạng rõ ràng |
| Phù hợp công thức dài | Không; chi phí tăng bậc hai | Có; thời gian tuyến tính |

Phiên bản Python đo: 3.14.5. Mỗi ô là một lượt đo trên máy hiện tại. Khi n gấp đôi, giải pháp 1 tăng xấp xỉ 3,8× rồi 3,9×, gần mức tăng bậc hai; giải pháp 2 tăng khoảng 2× mỗi lần, gần tuyến tính.

| n | Giải pháp 1 (ms) | Giải pháp 2 (ms) |
|---:|---:|---:|
| 1.000 | 2.19 | 0.28 |
| 2.000 | 8.39 | 0.56 |
| 4.000 | 32.78 | 1.09 |

**Lựa chọn:** dùng giải pháp 2 trong ứng dụng Haravan vì công thức có thể dài, evaluator tuyến tính đạt yêu cầu 200.001 token trong một giây và quy tắc stack thể hiện tự nhiên cách tính hậu tố. Giải pháp 1 hữu ích để minh họa thao tác thay/rút gọn nhưng không phù hợp xử lý công thức dài.
