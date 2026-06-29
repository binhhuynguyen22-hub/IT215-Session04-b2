from fastapi import FastAPI
app = FastAPI()
orders = [
    {"id": 1, "customer_name": "Nguyễn Văn An", "total": 250000, "status": "pending"},
    {"id": 2, "customer_name": "Trần Thị Bình", "total": 500000, "status": "paid"},
    {"id": 3, "customer_name": "Lê Văn Cường", "total": 150000, "status": "cancelled"},
    {"id": 4, "customer_name": "Phạm Thị Dung", "total": 320000, "status": "pending"}
]
@app.get("/orders/status/{status}")
def get_orders_by_status(status: str):
    return orders

# phân tích lỗi
# 1. endpoint hiện tại có path parameter
# 2. path parameter trong bài là status
# 3. khi gọi orders/status/pending thì biến status nhận giá trị là "pending"
# 4. API trả về sai dữ liệu là vì trong get_orders_by_status không lọc dữ liệu 
# 5. là dòng return orders
# sửa code
from fastapi import FastAPI

app = FastAPI()

orders = [
    {"id": 1, "customer_name": "Nguyễn Văn An", "total": 250000, "status": "pending"},
    {"id": 2, "customer_name": "Trần Thị Bình", "total": 500000, "status": "paid"},
    {"id": 3, "customer_name": "Lê Văn Cường", "total": 150000, "status": "cancelled"},
    {"id": 4, "customer_name": "Phạm Thị Dung", "total": 320000, "status": "pending"}
]

@app.get("/orders/status/{status}")
def get_order_tatus(status:str):
    valid_status = ["pending","paid","cancelled"]

    if status not in valid_status:
        return{
            "message":"Trạng thái đơn hàng không hợp lệ"
        }
    list = []
    for item in orders:
        if item["status"] == status:
            list.append(item)
    return list