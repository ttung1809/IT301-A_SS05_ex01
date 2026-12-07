"""Lộ trình nhiều điểm dừng của GrabCar, lưu bằng mảng động tự cài."""

class Route:
    # ... (các phương thức __init__, __len__, stops, _resize, append giữ nguyên) ...

    def insert(self, index, value):
        # 1. Chuẩn hóa chỉ số giống list.insert
        if index < 0:
            index = max(0, index + self._size)
        elif index > self._size:
            index = self._size

        # 2. Mở rộng vùng lưu trữ nếu đã đầy
        if self._size == self._capacity:
            self._resize(2 * self._capacity)

        # 3. Dịch phải từ cuối về index để tạo chỗ
        for j in range(self._size, index, -1):
            self._data[j] = self._data[j - 1]
            self.moves += 1

        # 4. Ghi giá trị mới và tăng kích thước
        self._data[index] = value
        self._size += 1