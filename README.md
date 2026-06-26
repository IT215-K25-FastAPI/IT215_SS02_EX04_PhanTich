# [Phân tích] API lấy danh sách sách sắp hết hàng

## Cấu trúc project

```
EX02/
├── main.py       # FastAPI app
└── README.md     # Phân tích & tài liệu
```

---

## 1. Phân tích Input/Output

|                            | Chi tiết                                                    |
| -------------------------- | ----------------------------------------------------------- |
| **Input**                  | Không có (không dùng path/query parameter hay request body) |
| **Output**                 | JSON object gồm `message` + `data` (list sách)              |
| **Điều kiện sắp hết hàng** | `quantity <= 5` VÀ `quantity >= 0` VÀ có trường `quantity`  |

---

## 2. Hai giải pháp đề xuất

### Giải pháp 1 — Vòng lặp `for`

```python
result = []
for book in books:
    if "quantity" not in book:
        continue
    if book["quantity"] < 0:
        continue
    if book["quantity"] <= 5:
        result.append(book)
```

### Giải pháp 2 — List comprehension

```python
result = [
    book for book in books
    if "quantity" in book
    and book["quantity"] >= 0
    and book["quantity"] <= 5
]
```

---

## 3. So sánh và lựa chọn giải pháp

| Tiêu chí             | Vòng lặp `for`                 | List comprehension             |
| -------------------- | ------------------------------ | ------------------------------ |
| Độ dễ hiểu           | ✅ Rõ từng bước                | ⚠️ Cần quen cú pháp            |
| Độ ngắn gọn          | ❌ Dài hơn                     | ✅ Ngắn gọn hơn                |
| Dễ xử lý bẫy dữ liệu | ✅ Dễ thêm `continue`, log lỗi | ⚠️ Khó debug hơn               |
| Dễ bảo trì           | ✅ Dễ chỉnh sửa logic          | ⚠️ Phức tạp khi thêm điều kiện |

> **Chọn: Vòng lặp `for`** — vì bài có nhiều bẫy dữ liệu, dễ bảo trì và mở rộng.

---

## 4. Thiết kế các bước xử lý

```
1. Khởi tạo FastAPI app
2. Khai báo danh sách books
3. Tạo endpoint GET /books/low-stock
4. Duyệt từng sách trong danh sách
5. Bỏ qua sách thiếu trường "quantity"
6. Bỏ qua sách có quantity < 0
7. Lấy các sách có quantity <= 5
8. Nếu không có kết quả → trả về message + data: []
9. Nếu có kết quả → trả về message + data: [list sách]
```

---

## 5. Các bẫy dữ liệu đã xử lý

| #   | Bẫy                          | Xử lý                                   |
| --- | ---------------------------- | --------------------------------------- |
| 1   | Sách thiếu trường `quantity` | `if "quantity" not in book: continue`   |
| 2   | Sách có `quantity` âm        | `if book["quantity"] < 0: continue`     |
| 3   | Không có sách nào sắp hết    | Trả về `{"message": "...", "data": []}` |

---

## 6. Kết quả mong đợi

```
GET /books/low-stock  →  200 OK

{
  "message": "Danh sách sách sắp hết hàng",
  "data": [
    {"id": 2, "title": "FastAPI Beginner", "quantity": 3},
    {"id": 3, "title": "Clean Code",       "quantity": 5},
    {"id": 4, "title": "Database Design",  "quantity": 0}
  ]
}
```

---

## 7. Cách chạy

```bash
cd EX02
python -m uvicorn main:app --reload
```

Mở trình duyệt:

- **Test API:** http://127.0.0.1:8000/books/low-stock
- **Swagger Docs:** http://127.0.0.1:8000/docs
