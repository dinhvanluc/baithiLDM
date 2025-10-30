from pymongo import MongoClient
from bson import ObjectId

# ====== 1. KẾT NỐI MONGODB ======
client = MongoClient("mongodb://localhost:27017/")
db = client["eShop"]
orders = db["OrderCollection"]

# ====== 2. THÊM NHIỀU ĐƠN HÀNG (INSERT MANY) ======
sample_orders = [
    {
        "orderid": 1,
        "products": [
            {"product_id": "quanau", "product_name": "quan au", "size": "XL", "price": 10, "quantity": 1},
            {"product_id": "somi", "product_name": "ao so mi", "size": "XL", "price": 10.5, "quantity": 2}
        ],
        "total_amount": 31,
        "delivery_address": "Hanoi"
    },
    {
        "orderid": 2,
        "products": [
            {"product_id": "aokhoac", "product_name": "ao khoac", "size": "L", "price": 25, "quantity": 1}
        ],
        "total_amount": 25,
        "delivery_address": "Danang"
    }
]

# Xóa cũ và thêm mới (cho sạch dữ liệu)
orders.delete_many({})
orders.insert_many(sample_orders)
print("✅ Đã thêm dữ liệu mẫu vào OrderCollection")

# ====== 3. CẬP NHẬT ĐỊA CHỈ GIAO HÀNG ======
orders.update_one(
    {"orderid": 1},
    {"$set": {"delivery_address": "Ho Chi Minh City"}}
)
print("✅ Đã cập nhật địa chỉ giao hàng cho orderid = 1")

# ====== 4. XÓA MỘT ĐƠN HÀNG ======
orders.delete_one({"orderid": 2})
print("✅ Đã xóa orderid = 2")

# ====== 5. HIỂN THỊ TOÀN BỘ ĐƠN HÀNG DƯỚI DẠNG BẢNG ======
print("\n📦 DANH SÁCH ĐƠN HÀNG:")
print("{:<3} {:<15} {:<8} {:<8} {:<8}".format("No", "Product name", "Price", "Qty", "Total"))

cursor = orders.find()
for order in cursor:
    no = 1
    for p in order["products"]:
        total = p["price"] * p["quantity"]
        print("{:<3} {:<15} {:<8} {:<8} {:<8}".format(no, p["product_name"], p["price"], p["quantity"], total))
        no += 1

# ====== 6. TÍNH TỔNG SỐ TIỀN TẤT CẢ ĐƠN ======
pipeline = [
    {"$group": {"_id": None, "total_sum": {"$sum": "$total_amount"}}}
]
result = list(orders.aggregate(pipeline))
if result:
    print("\n💰 Tổng tiền của tất cả đơn hàng:", result[0]["total_sum"])

# ====== 7. ĐẾM SỐ LƯỢNG SẢN PHẨM CÓ product_id = 'somi' ======
count_somi = 0
for order in orders.find():
    for p in order["products"]:
        if p["product_id"] == "somi":
            count_somi += p["quantity"]

print("🧾 Tổng số lượng sản phẩm 'somi':", count_somi)
