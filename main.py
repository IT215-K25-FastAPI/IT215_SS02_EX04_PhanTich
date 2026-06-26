from fastapi import FastAPI

app = FastAPI()

books = [
    {"id": 1, "title": "Python Basic", "quantity": 12},
    {"id": 2, "title": "FastAPI Beginner", "quantity": 3},
    {"id": 3, "title": "Clean Code", "quantity": 5},
    {"id": 4, "title": "Database Design", "quantity": 0},
    {"id": 5, "title": "Web API Design", "quantity": 20},
    # Bẫy dữ liệu (bỏ comment để test):
    # {"id": 6, "title": "Java Basic"},                       # thiếu quantity
    # {"id": 7, "title": "Spring Boot", "quantity": -2},      # quantity âm
]


@app.get("/books/low-stock")
def get_low_stock_books():
    result = []

    for book in books:
        # Bẫy 1: thiếu trường quantity → bỏ qua
        if "quantity" not in book:
            continue

        # Bẫy 2: quantity âm → dữ liệu không hợp lệ, bỏ qua
        if book["quantity"] < 0:
            continue

        # Lấy sách có quantity <= 5 (sắp hết hàng)
        if book["quantity"] <= 5:
            result.append(book)

    # Bẫy 3: không có sách nào thỏa điều kiện
    if not result:
        return {"message": "Không có sách nào sắp hết hàng", "data": []}

    return {"message": "Danh sách sách sắp hết hàng", "data": result}
