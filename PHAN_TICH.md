Dưới đây là bản bổ sung đầy đủ 3 tệp để nộp lại. Bạn dán đúng tên tệp, đặc biệt là `PHAN_TICH.md` (không phải `PHANTICH.md`) và thêm `test_lo_trinh.py`.

## 1. `lo_trinh.py`

```python
"""Lộ trình nhiều điểm dừng của GrabCar, lưu bằng mảng động tự cài."""


class Route:
    # Lộ trình GrabCar nhiều điểm dừng, lưu bằng mảng động tự cài (Lesson 04).
    # moves đếm số tham chiếu đã dịch khi chèn; copies đếm số tham chiếu đã chép khi mở rộng.
    def __init__(self):
        self._capacity = 1
        self._size = 0
        self._data = [None] * self._capacity
        self.moves = self.copies = 0

    def __len__(self):
        return self._size

    def stops(self):
        return [self._data[j] for j in range(self._size)]

    def _resize(self, new_capacity):
        new_data = [None] * new_capacity
        for j in range(self._size):
            new_data[j] = self._data[j]
            self.copies += 1
        self._data = new_data
        self._capacity = new_capacity

    def append(self, value):
        if self._size == self._capacity:
            self._resize(2 * self._capacity)
        self._data[self._size] = value
        self._size += 1

    def insert(self, index, value):
        # Chèn điểm dừng value để nó có chỉ số index; index âm tính từ cuối,
        # index nhỏ hơn -len thì chèn đầu, lớn hơn len thì chèn cuối (giống list.insert).
        if index < 0:
            index += self._size
            if index < 0:
                index = 0
        elif index > self._size:
            index = self._size

        if self._size == self._capacity:
            self._resize(2 * self._capacity)

        # Dịch từ cuối về index + 1 để không ghi đè phần tử chưa kịp dịch.
        for j in range(self._size, index, -1):
            self._data[j] = self._data[j - 1]
            self.moves += 1

        self._data[index] = value
        self._size += 1


if __name__ == "__main__":
    route = Route()
    for stop in ("Đón khách", "Bến Thành", "Sân bay"):
        route.append(stop)

    route.insert(1, "Chợ Lớn")
    print("Chèn Chợ Lớn vào chỉ số 1:", route.stops(), "| dịch:", route.moves)

    route.insert(-1, "Quận 3")
    print("Chèn Quận 3 trước điểm cuối:", route.stops())

    route.insert(0, "Đổ xăng")
    print("Chèn Đổ xăng vào đầu:", route.stops())

    route.insert(99, "Về nhà")
    print("Chèn cuối:", route.stops(), "| số điểm:", len(route))
```

## 2. `test_lo_trinh.py`

```python
from lo_trinh import Route


def test_lo_trinh_rong():
    route = Route()
    route.insert(0, "A")
    assert route.stops() == ["A"]
    assert len(route) == 1
    assert route.moves == 0


def test_chen_khi_day():
    route = Route()
    for stop in ("A", "B"):
        route.append(stop)

    assert route._capacity == 2
    assert route._size == 2

    route.insert(1, "X")

    assert route.stops() == ["A", "X", "B"]
    assert len(route) == 3
    assert route._capacity == 4
    assert route.moves == 1


def test_chi_so_am():
    route = Route()
    for stop in ("A", "B", "C"):
        route.append(stop)

    route.insert(-1, "X")
    assert route.stops() == ["A", "B", "X", "C"]

    route.insert(-99, "Y")
    assert route.stops() == ["Y", "A", "B", "X", "C"]


def test_chi_so_vuot():
    route = Route()
    for stop in ("A", "B", "C"):
        route.append(stop)

    route.insert(99, "Z")
    assert route.stops() == ["A", "B", "C", "Z"]
    assert len(route) == 4
    assert route.moves == 0
```

## 3. `PHAN_TICH.md`

```markdown
# PHÂN TÍCH

## 1. Chạy tay lần chèn "Chợ Lớn" vào chỉ số 1 bằng mã cũ

Trước khi chèn:

- `_size = 3`
- `_capacity = 4`
- `_data = ["Đón khách", "Bến Thành", "Sân bay", None]`

Mã cũ dùng vòng dịch sai chiều:

```python
for j in range(index, self._size):
    self._data[j + 1] = self._data[j]
    self.moves += 1
```

Với `index = 1`, `_size = 3`:

- `j = 1`: `_data[2] = _data[1]`
  - `_data = ["Đón khách", "Bến Thành", "Bến Thành", None]`
  - `moves = 1`
- `j = 2`: `_data[3] = _data[2]`
  - `_data = ["Đón khách", "Bến Thành", "Bến Thành", "Bến Thành"]`
  - `moves = 2`
- Gán `_data[1] = "Chợ Lớn"`
  - `_data = ["Đón khách", "Chợ Lớn", "Bến Thành", "Bến Thành"]`

Vòng `j = 1` đã ghi đè `"Sân bay"` tại ô 2 trước khi `"Sân bay"` được dịch sang ô 3, nên `"Sân bay"` bị mất và `"Bến Thành"` bị lặp.

## 2. Vòng dịch đúng chiều và đếm số lần dịch

Vòng dịch đúng phải đi từ cuối về `index + 1`:

```python
for j in range(self._size, index, -1):
    self._data[j] = self._data[j - 1]
    self.moves += 1
```

Chạy tay lại lần chèn `"Chợ Lớn"` vào chỉ số 1:

- `j = 3`: `_data[3] = _data[2]` → `"Sân bay"` được dịch sang ô 3
- `j = 2`: `_data[2] = _data[1]` → `"Bến Thành"` được dịch sang ô 2
- Gán `_data[1] = "Chợ Lớn"`

Kết quả:

```text
["Đón khách", "Chợ Lớn", "Bến Thành", "Sân bay"]
```

Số lần dịch: `moves = 2`.

## 3. Vì sao lần chèn thứ hai báo `IndexError`?

Sau lần chèn đầu bằng mã cũ:

- `_size = 4`
- `_capacity = 4`

Lúc này mảng đã đầy. Mã cũ không kiểm tra và gọi `_resize` trước khi chèn, nên khi dịch phần tử sẽ ghi vào `_data[4]` — nằm ngoài vùng chỉ số hợp lệ `0..3` của mảng có capacity 4.

Ngoài ra mã cũ không chuẩn hóa chỉ số âm. Với `index = -1`, mã cũ giữ nguyên `-1`, khiến vòng lặp bắt đầu từ `-1` và ghi vào các chỉ số âm, sai hoàn toàn.

Vì vậy lỗi thứ hai gồm cả hai nguyên nhân:

1. Không xử lý chỉ số âm.
2. Không `_resize` khi mảng đầy trước khi chèn.

## 4. Mã cũ xử lý `index = -1` và `index = -99` thế nào?

Mã cũ chỉ có:

```python
if index > self._size:
    index = self._size
```

Nó không xử lý chỉ số âm.

- `index = -1`: mã cũ giữ nguyên `-1`. Theo đặc tả phải đổi thành `_size - 1`, tức chèn trước điểm cuối.
- `index = -99`: mã cũ giữ nguyên `-99`. Theo đặc tả, nếu sau khi cộng `_size` vẫn nhỏ hơn 0 thì phải kẹp về `0`, tức chèn vào đầu.

## 5. Bảng số tham chiếu phải dịch với lộ trình 6 điểm

Với lộ trình có `n = 6` điểm:

| Vị trí chèn | Chỉ số chuẩn | Số tham chiếu phải dịch |
|---|---:|---:|
| Đầu | 0 | 6 |
| Giữa | 2 | 4 |
| Cuối (`len`) | 6 | 0 |

Độ phức tạp:

- Trường hợp xấu nhất: `O(n)` — chèn vào đầu phải dịch toàn bộ phần tử; nếu phải mở rộng mảng cũng mất `O(n)`.
- Trường hợp tốt nhất: `O(1)` — chèn vào cuối khi mảng còn chỗ, không phải dịch phần tử nào.

## 6. Bốn bộ dữ liệu thử

| Bộ | Dữ liệu ban đầu | Thao tác | Kết quả mong đợi |
|---|---|---|---|
| Lộ trình rỗng | `[]` | `insert(0, "A")` | `["A"]`, `len = 1` |
| Chèn khi đầy | `["A", "B"]`, capacity = 2, size = 2 | `insert(1, "X")` | `["A", "X", "B"]`, `len = 3`, capacity = 4 |
| Chỉ số âm | `["A", "B", "C"]` | `insert(-1, "X")`; sau đó `insert(-99, "Y")` | `["A", "B", "X", "C"]`; sau đó `["Y", "A", "B", "X", "C"]` |
| Chỉ số vượt | `["A", "B", "C"]` | `insert(99, "Z")` | `["A", "B", "C", "Z"]`, `len = 4` |
```

Sau khi thay 3 tệp trên, chạy:

```bash
python lo_trinh.py
pytest -q
```

Kết quả `lo_trinh.py` phải in đúng 4 dòng như đề bài, và `pytest -q` phải báo `4 passed`.