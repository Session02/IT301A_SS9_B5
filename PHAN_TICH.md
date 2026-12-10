# Phân tích lỗi: SlipStack (Tiki)

## 1. Chuỗi nút sau ba lần push

```
head -> [PX03] -> [PX02] -> [PX01] -> None        _size = 3
```
(đỉnh ở head; mỗi lần push tạo nút mới trỏ vào head cũ rồi làm head mới)

## 2. Vì sao pop luôn ra PX03

Mã cũ của `pop` chỉ đọc `self.head.value` rồi `return`. Nó **không đổi `head`** và **không giảm `_size`**. Sau lần pop đầu, `head` vẫn trỏ nút PX03, nên lần pop sau lại đọc PX03. `_size` luôn 3 và `is_empty()` luôn `False`, vì `head` không bao giờ thành `None`. Vì vậy PX01, PX02 không bao giờ tới lượt và chồng không bao giờ rỗng.

## 3. Sửa pop

```python
value = self.head.value      # 1. đọc giá trị trước
self.head = self.head.next   # 2. chuyển head sang nút thứ hai
self._size -= 1              # 3. giảm số phiếu
return value
```
Nếu làm bước 2 trước bước 1 thì `self.head.value` đã là giá trị của nút thứ hai (hoặc lỗi `AttributeError` khi chỉ còn 1 nút vì `head` thành `None`), nên trả sai phiếu. Muốn đổi thứ tự thì phải lưu nút cũ vào biến tạm (`node = self.head`) trước.

## 4. Nút PX03 cũ sau khi sửa

Sau khi sửa, không còn gì trỏ tới nút PX03: `head` đã sang PX02, và không có nút nào trỏ ngược lại. (Biến `value` chỉ giữ chuỗi "PX03", không giữ nút.) Python đếm tham chiếu, số đếm về 0 nên nút được thu dọn tự động (garbage collector), không cần tự giải phóng.

## 5. Vì sao peek trả None là sai

Đặc tả yêu cầu `IndexError("ngăn xếp rỗng")`. `None` có thể bị hiểu nhầm là một phiếu hợp lệ. Ví dụ ở màn hình quầy: code kiểu `print("Phiếu tiếp theo:", slips.peek())` sẽ hiện "Phiếu tiếp theo: None" như thể có phiếu tên None, hoặc `slips.peek().upper()` sẽ lỗi `AttributeError` giữa ca làm việc, và trưởng ca không biết là chồng đã hết.

## 6. Big-O

| Hàm | Thời gian | Ghi chú |
|---|---|---|
| `push` | O(1) | tạo nút, đổi head |
| `pop` | O(1) | đổi head |
| `peek` | O(1) | đọc head |
| `size` | O(1) | trả `_size` |

Cần `_size` vì đếm nút phải duyệt cả chuỗi, O(n) mỗi lần màn hình làm mới. Có `_size` thì chỉ cần cập nhật ±1 ở push/pop. Bộ nhớ phụ của mọi thao tác: O(1).

## 7. Bốn bộ dữ liệu thử (có trong `test_chong_phieu.py`)

| Dữ liệu | Mong đợi |
|---|---|
| push PX01, PX02, PX03; pop hai lần | PX03, PX02; còn 1; peek = PX01 |
| chồng 1 phiếu: pop; rồi pop, peek | pop = PX01, rỗng, size 0, head None; pop và peek báo `IndexError("ngăn xếp rỗng")` |
| push PX01, PX02; pop hết; push PX09 | peek = PX09, size 1, không rỗng |
| push PX01, PX02; peek hai lần | cả hai lần PX02, size vẫn 2 |

## 8. So với ArrayStack (list, đỉnh ở cuối)

| | SlipStack (chuỗi nút) | ArrayStack (list) |
|---|---|---|
| push / pop / peek | O(1) mỗi lần, ổn định | O(1) phân bổ (amortized); thỉnh thoảng push phải cấp lại mảng, O(n) |
| size | O(1) nhờ `_size` | O(1) (`len`) |
| Bộ nhớ thêm mỗi phiếu | 1 con trỏ `next` + đối tượng Node | không có con trỏ, nhưng mảng có chỗ dư để dự phòng |
| Cache / tốc độ thực tế | nút rải rác trong bộ nhớ, chậm hơn | liên tục trong bộ nhớ, thường nhanh hơn |

Chuỗi nút hợp khi cần mỗi thao tác đều O(1) đúng nghĩa; list hợp khi muốn đơn giản và nhanh trong thực tế.

## 9. Kiểm tra

`python chong_phieu.py` in đúng 3 dòng của đề; `pytest -q`: 4 test xanh.
