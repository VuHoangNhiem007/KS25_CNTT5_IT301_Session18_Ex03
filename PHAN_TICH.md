
# Phân tích và thiết kế: lịch suất chiếu Galaxy Cinema

## 1. Input / Output

| Chức năng | Dữ liệu nhập | Kết quả khi hợp lệ | Trường hợp lỗi |
|---|---|---|---|
| Xem suất chiếu | Lựa chọn 1 hoặc 2 | In danh sách suất chiếu đã sắp xếp và số lượt Bubble Sort | Menu phụ sai: Lựa chọn không hợp lệ, vui lòng nhập 1 hoặc 2. |
| Thêm suất chiếu | Mã suất, tên phim, giờ chiếu, số ghế | Thêm suất mới vào danh sách và in mã suất | Mã trống hoặc trùng, tên phim trống, giờ sai định dạng, số ghế không hợp lệ |
| Đặt vé | Mã suất, số vé | Trừ số ghế và in số ghế còn lại | Mã không tồn tại, số vé không hợp lệ hoặc số vé lớn hơn số ghế còn lại |
| Thoát | Lựa chọn 4 | In Tạm biệt! và kết thúc chương trình | Không có |
| Menu chính | Lựa chọn từ 1 đến 4 | Thực hiện chức năng tương ứng | Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4. |

### 1.1. Chức năng xem suất chiếu

**Input:**
- Lựa chọn 1: Xếp theo giờ chiếu.
- Lựa chọn 2: Xếp theo số ghế trống.

**Output:**
- Danh sách suất chiếu được sắp xếp.
- Suất có 0 ghế hiển thị là Hết vé.
- Cuối danh sách in số lượt Bubble Sort đã chạy.

**Các trường hợp:**
- Theo giờ: giờ chiếu tăng dần, cùng giờ thì mã suất tăng dần.
- Theo ghế: số ghế trống giảm dần, cùng số ghế thì mã suất tăng dần.
- Lựa chọn menu phụ khác 1 hoặc 2: in thông báo lỗi.
- Danh sách gốc không bị thay đổi sau khi xem.

### 1.2. Chức năng thêm suất chiếu

**Input:**
- Mã suất: chuỗi ký tự.
- Tên phim: chuỗi ký tự.
- Giờ chiếu: chuỗi HH:MM.
- Số ghế trống: số nguyên từ 0 đến 200.

**Output:**
- Thêm suất chiếu thành công và trả về mã suất viết hoa.

**Các trường hợp lỗi:**

| Trường hợp | Thông báo |
|---|---|
| Mã suất trống hoặc trùng | Mã suất trống hoặc đã có: <mã> |
| Tên phim trống | Tên phim không được để trống |
| Giờ không đúng định dạng hoặc ngoài phạm vi | Giờ chiếu phải có dạng HH:MM từ 08:00 đến 23:59 |
| Số ghế không phải số nguyên hoặc ngoài phạm vi 0-200 | Số ghế phải là số nguyên từ 0 đến 200 |

Các giờ không hợp lệ bao gồm:
- 07:59
- 24:00
- 9:15
- 09:60
- 09-15
- ab:cd

Mã suất không phân biệt chữ hoa và chữ thường. Ví dụ s1 và S1 được xem là cùng một mã.

### 1.3. Chức năng đặt vé

**Input:**
- Mã suất chiếu.
- Số vé cần đặt từ 1 đến 10.

**Output:**
- Trừ số ghế trống sau khi đặt vé thành công.
- Trả về số ghế còn lại.

**Các trường hợp lỗi:**

| Trường hợp | Thông báo |
|---|---|
| Số vé nhỏ hơn 1 hoặc lớn hơn 10 | Số vé phải từ 1 đến 10 |
| Mã suất không tồn tại | Không có suất <mã> |
| Số vé lớn hơn số ghế còn lại | Suất <mã> chỉ còn <k> ghế |

Nếu đặt vé không thành công thì số ghế của suất chiếu không bị thay đổi.

### 1.4. Chức năng thoát

**Input:** Lựa chọn 4.

**Output:** In Tạm biệt! và kết thúc vòng lặp menu.

---

## 2. Luồng chương trình

### 2.1. Luồng chương trình chính

1. Khởi tạo danh sách suất chiếu bằng hàm make_shows().
2. Hiển thị menu chính.
3. Nhận lựa chọn của người dùng.
4. Nếu lựa chọn là 1:
   - Hiển thị menu phụ.
   - Nhận cách sắp xếp.
   - Nếu chọn 1 thì gọi sort_shows(shows, "gio").
   - Nếu chọn 2 thì gọi sort_shows(shows, "ghe").
   - In danh sách đã sắp xếp và số lượt.
5. Nếu lựa chọn là 2:
   - Nhập mã suất, tên phim, giờ chiếu và số ghế.
   - Gọi add_show().
   - Nếu hợp lệ thì thêm suất mới.
   - Nếu không hợp lệ thì in thông báo lỗi.
6. Nếu lựa chọn là 3:
   - Nhập mã suất và số vé.
   - Gọi book().
   - Nếu hợp lệ thì cập nhật số ghế.
   - Nếu không hợp lệ thì in thông báo lỗi.
7. Nếu lựa chọn là 4:
   - In Tạm biệt!
   - Kết thúc chương trình.
8. Nếu lựa chọn không hợp lệ thì in thông báo và quay lại menu.

### 2.2. Mã giả

```text
BẮT ĐẦU

    shows = make_shows()

    LẶP VÔ HẠN:
        Hiển thị menu chính
        Nhập lựa chọn

        NẾU lựa chọn = 1:
            Hiển thị menu phụ
            Nhập cách xếp

            NẾU cách xếp = 1:
                rows, passes = sort_shows(shows, "gio")
            NGƯỢC LẠI NẾU cách xếp = 2:
                rows, passes = sort_shows(shows, "ghe")
            NGƯỢC LẠI:
                In thông báo lỗi
                TIẾP TỤC

            In danh sách rows
            In số lượt passes

        NGƯỢC LẠI NẾU lựa chọn = 2:
            Nhập mã, tên phim, giờ, số ghế
            THỬ:
                add_show()
                In thông báo thành công
            NẾU CÓ LỖI:
                In thông báo lỗi

        NGƯỢC LẠI NẾU lựa chọn = 3:
            Nhập mã suất và số vé
            THỬ:
                book()
                In số ghế còn lại
            NẾU CÓ LỖI:
                In thông báo lỗi

        NGƯỢC LẠI NẾU lựa chọn = 4:
            In "Tạm biệt!"
            THOÁT VÒNG LẶP

        NGƯỢC LẠI:
            In thông báo lựa chọn không hợp lệ

KẾT THÚC
```

---

## 3. Hàm so sánh cho hai cách xếp

### 3.1. Xếp theo giờ chiếu

Điều kiện suất a đứng trước suất b:

- Nếu giờ của a nhỏ hơn giờ của b thì a đứng trước.
- Nếu giờ bằng nhau thì so sánh mã suất.
- Mã suất nhỏ hơn theo thứ tự chữ cái sẽ đứng trước.

Biểu thức:

```python
a[2] < b[2] or (a[2] == b[2] and a[0] < b[0])
```

Trong đó:
- a[0]: Mã suất.
- a[2]: Giờ chiếu.

### 3.2. Xếp theo số ghế trống

Điều kiện suất a đứng trước suất b:

- Nếu số ghế của a lớn hơn số ghế của b thì a đứng trước.
- Nếu số ghế bằng nhau thì so sánh mã suất.
- Mã suất nhỏ hơn theo thứ tự chữ cái sẽ đứng trước.

Biểu thức:

```python
a[3] > b[3] or (a[3] == b[3] and a[0] < b[0])
```

Trong đó:
- a[0]: Mã suất.
- a[3]: Số ghế trống.

### 3.3. Thuật toán Bubble Sort có cờ dừng sớm

Các bước thực hiện:

1. Tạo bản sao danh sách gốc.
2. Khởi tạo biến passes = 0.
3. Bắt đầu vòng lặp ngoài.
4. Đặt cờ swapped = False.
5. Tăng số lượt passes lên 1.
6. Duyệt từng cặp phần tử liền kề.
7. Nếu hai phần tử sai thứ tự thì đổi chỗ và đặt swapped = True.
8. Sau khi duyệt hết một lượt:
   - Nếu swapped = False thì dừng.
   - Nếu swapped = True thì tiếp tục lượt tiếp theo.
9. Trả về danh sách đã xếp và số lượt.

### 3.4. Lưu đồ thuật toán

```mermaid
flowchart TD
    A([Bắt đầu]) --> B[Sao chép danh sách]
    B --> C[Khởi tạo passes = 0]
    C --> D{Còn lượt duyệt?}
    D -- Không --> K[Trả về danh sách và passes]
    D -- Có --> E[swapped = False]
    E --> F[passes = passes + 1]
    F --> G[Duyệt các cặp liền kề]
    G --> H{Hai suất sai thứ tự?}
    H -- Có --> I[Đổi chỗ và swapped = True]
    H -- Không --> J[Tiếp tục duyệt]
    I --> J
    J --> L{Còn cặp cần xét?}
    L -- Có --> G
    L -- Không --> M{swapped = False?}
    M -- Có --> K
    M -- Không --> D
    K --> N([Kết thúc])
```

---

## 4. Chạy tay Bubble Sort theo giờ trên 5 suất mẫu

### 4.1. Danh sách ban đầu

Thứ tự nhập ban đầu:

| Vị trí | Mã | Giờ chiếu |
|---|---|---|
| 1 | S1 | 19:30 |
| 2 | S2 | 09:15 |
| 3 | S3 | 14:00 |
| 4 | S4 | 10:45 |
| 5 | S5 | 21:50 |

Mục tiêu: Sắp xếp giờ chiếu tăng dần.

### 4.2. Lượt 1

Khởi tạo:

```python
swapped = False
```

So sánh các cặp liền kề:

- S1 (19:30) và S2 (09:15): Sai thứ tự, đổi chỗ.
- S1 (19:30) và S3 (14:00): Sai thứ tự, đổi chỗ.
- S1 (19:30) và S4 (10:45): Sai thứ tự, đổi chỗ.
- S1 (19:30) và S5 (21:50): Đúng thứ tự, giữ nguyên.

Danh sách sau lượt 1:

```text
[S2, S3, S4, S1, S5]
```

Cờ:

```text
swapped = True
```

Vì có đổi chỗ nên tiếp tục lượt 2.

### 4.3. Lượt 2

Khởi tạo lại:

```python
swapped = False
```

So sánh:

- S2 (09:15) và S3 (14:00): Đúng thứ tự.
- S3 (14:00) và S4 (10:45): Sai thứ tự, đổi chỗ.
- S3 (14:00) và S1 (19:30): Đúng thứ tự.
- S1 (19:30) và S5 (21:50): Đúng thứ tự.

Danh sách sau lượt 2:

```text
[S2, S4, S3, S1, S5]
```

Cờ:

```text
swapped = True
```

Vì có đổi chỗ nên tiếp tục lượt 3.

### 4.4. Lượt 3

Khởi tạo lại:

```python
swapped = False
```

So sánh:

- S2 (09:15) và S4 (10:45): Đúng thứ tự.
- S4 (10:45) và S3 (14:00): Đúng thứ tự.
- S3 (14:00) và S1 (19:30): Đúng thứ tự.
- S1 (19:30) và S5 (21:50): Đúng thứ tự.

Không có cặp nào cần đổi chỗ.

Danh sách sau lượt 3:

```text
[S2, S4, S3, S1, S5]
```

Cờ:

```text
swapped = False
```

Thuật toán dừng.

### 4.5. Tổng hợp kết quả

| Lượt | Danh sách sau lượt | swapped |
|---|---|---|
| Ban đầu | S1, S2, S3, S4, S5 | - |
| 1 | S2, S3, S4, S1, S5 | True |
| 2 | S2, S4, S3, S1, S5 | True |
| 3 | S2, S4, S3, S1, S5 | False |

Kết quả cuối cùng:

```text
S2 | 09:15
S4 | 10:45
S3 | 14:00
S1 | 19:30
S5 | 21:50

(xếp xong sau 3 lượt)
```

### 4.6. Vì sao lượt cuối không đổi chỗ nhưng vẫn phải chạy?

Sau lượt 2, danh sách có thể đã được sắp xếp hoàn chỉnh.

Tuy nhiên, thuật toán chưa thể khẳng định chắc chắn rằng danh sách đã đúng thứ tự nếu chưa kiểm tra các cặp liền kề.

Vì vậy, lượt 3 vẫn cần thực hiện để kiểm tra.

Khi duyệt hết danh sách mà không có lần đổi chỗ nào, biến swapped vẫn bằng False.

Điều này chứng minh danh sách đã được sắp xếp và thuật toán có thể dừng.

**Lưu ý:** Với danh sách đã sắp xếp từ trước, Bubble Sort chỉ cần chạy 1 lượt kiểm tra. Nếu danh sách rỗng thì trả về 0 lượt.
