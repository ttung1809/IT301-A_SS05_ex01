Dưới đây là nội dung đầy đủ cho tệp `PHAN_TICH.md`:

```markdown
# PHÂN TÍCH LỖI – Bài 06: Nhiều điểm dừng

## 1. Chạy tay lần chèn "Chợ Lớn" vào chỉ số 1 bằng mã hiện tại

Sau khi `append` ba điểm `"Đón khách"`, `"Bến Thành"`, `"Sân bay"`:

```python
_data = ["Đón khách", "Bến Thành", "Sân bay", None]
_size = 3
_capacity = 4
```

Gọi:

```python
route.insert(1, "Chợ Lớn")
```

Mã cũ chạy vòng lặp:

```python
for j in range(index, self._size):   # range(1, 3)
    self._data[j + 1] = self._data[j]
    self.moves += 1
```

Diễn biến:

| Vòng | Lệnh gán | `_data` sau vòng |
|---|---|---|
| `j = 1` | `_data[2] = _data[1]` | `["Đón khách", "Bến Thành", "Bến Thành", None]` |
| `j = 2` | `_data[3] = _data[2]` | `["Đón khách", "Bến Thành", "Bến Thành", "Bến Thành"]` |

Sau vòng lặp, mã ghi:

```python
_data[1] = "Chợ Lớn"
```

Kết quả sai:

```python
["Đón khách", "Chợ Lớn", "Bến Thành", "Bến Thành"]
```

**Vòng làm mất `"Sân bay"` là vòng `j = 1`.**  
Lệnh `_data[2] = _data[1]` ghi `"Bến Thành"` đè lên ô đang chứa `"Sân bay"` trước khi `"Sân bay"` được dời sang ô 3. Vì vậy `"Sân bay"` biến mất và `"Bến Thành"` bị lặp.

## 2. Vòng dịch đúng chiều và chạy tay lại

Vòng dịch phải đi từ cuối về đầu:

```python
for j in range(self._size, index, -1):
    self._data[j] = self._data[j - 1]
    self.moves += 1
```

Chạy tay lại với:

```python
_data = ["Đón khách", "Bến Thành", "Sân bay", None]
_size = 3
index = 1
value = "Chợ Lớn"
```

| Vòng | Lệnh gán | `_data` sau vòng |
|---|---|---|
| `j = 3` | `_data[3] = _data[2]` | `["Đón khách", "Bến Thành", "Sân bay", "Sân bay"]` |
| `j = 2` | `_data[2] = _data[1]` | `["Đón khách", "Bến Thành", "Bến Thành", "Sân bay"]` |

Sau đó ghi:

```python
_data[1] = "Chợ Lớn"
```

Kết quả đúng:

```python
["Đón khách", "Chợ Lớn", "Bến Thành", "Sân bay"]
```

Số lần dịch: **2 lượt** (`moves = 2`). Không mất điểm nào.

## 3. Vì sao lần chèn thứ hai báo `IndexError`?

Sau lần chèn đầu bằng mã cũ, mảng đã bị sai và có:

```python
_size = 4
_capacity = 4
_data = ["Đón khách", "Chợ Lớn", "Bến Thành", "Bến Thành"]
```

Gọi:

```python
route.insert(-1, "Quận 3")
```

Mã cũ không chuẩn hóa chỉ số âm, nên `index` vẫn là `-1`. Vòng lặp là:

```python
for j in range(-1, 4):
    self._data[j + 1] = self._data[j]
```

Các bước:

- `j = -1`: `_data[0] = _data[-1]`
- `j = 0`: `_data[1] = _data[0]`
- `j = 1`: `_data[2] = _data[1]`
- `j = 2`: `_data[3] = _data[2]`
- `j = 3`: `_data[4] = _data[3]` → **lỗi**

Vì `_data` chỉ có 4 ô, chỉ số hợp lệ là `0..3`, nên gán vào `_data[4]` gây:

```python
IndexError: list assignment index out of range
```

Lúc xảy ra lỗi:

```python
_size = 4
_capacity = 4
```

Mảng đã đầy, nhưng mã cũ không gọi `_resize` trước khi dịch và chèn.

## 4. Xử lý chỉ số âm

Mã cũ không xử lý `index < 0`.

Theo đặc tả giống `list.insert`:

- `index = -1` phải được chuyển thành:

```python
index = -1 + _size
```

Tức chèn **trước phần tử cuối**.

- Với `_size = 6`, `index = -99`:

```python
index = max(0, -99 + 6) = max(0, -93) = 0
```

Tức chèn vào **đầu**.

Công thức đúng:

```python
if index < 0:
    index = max(0, index + self._size)
elif index > self._size:
    index = self._size
```

## 5. Bảng số tham chiếu phải dịch với lộ trình 6 điểm

Với `n = 6`, `insert(i, x)` phải dịch `n - i` tham chiếu.

| Chỉ số chèn | Số tham chiếu phải dịch |
|---|---:|
| `0` | `6 - 0 = 6` |
| `2` | `6 - 2 = 4` |
| `len` = `6` | `6 - 6 = 0` |

- **Xấu nhất:** `O(n)` khi chèn vào đầu hoặc giữa, hoặc khi mảng đầy phải `_resize`.
- **Tốt nhất:** `O(1)` khi chèn vào cuối và mảng chưa đầy.

## 6. Bốn bộ dữ liệu thử

| Bộ dữ liệu thử | Thao tác | Kết quả mong đợi |
|---|---|---|
| Lộ trình rỗng | `Route()` rồi `insert(0, "A")` | `["A"]`, `moves = 0` |
| Chèn khi đầy | `append("A")` để `_size = _capacity = 1`, rồi `insert(0, "B")` | `["B", "A"]`, `moves = 1`, `copies = 1` |
| Chỉ số âm | `append("A")`, `append("B")`, `append("C")`, rồi `insert(-1, "X")` | `["A", "B", "X", "C"]`, `moves = 1` |
| Chỉ số vượt | `append("A")`, `append("B")`, rồi `insert(99, "Z")` | `["A", "B", "Z"]`, `moves = 0` |

## 7. Kết luận

Mã cũ mắc hai lỗi chính:

1. **Vòng dịch đi sai chiều:** đi từ đầu đến cuối nên ghi đè phần tử chưa được dời, làm mất điểm dừng.
2. **Không chuẩn hóa chỉ số âm và không kiểm tra mở rộng vùng lưu trữ trước khi chèn:** dẫn đến `IndexError` khi chèn với chỉ số `-1` lúc mảng đã đầy.

Cách sửa:

- Chuẩn hóa `index` theo đặc tả `list.insert`.
- Nếu `_size == _capacity` thì gọi `_resize(2 * _capacity)` trước.
- Dịch phải bằng vòng lặp đi từ `_size` về `index + 1`.
- Ghi giá trị mới vào `_data[index]` và tăng `_size`.
```