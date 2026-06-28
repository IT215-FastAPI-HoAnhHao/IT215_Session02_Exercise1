# Phân tích:
# lỗi 1: sai định dạng dữ liệu: Hàm đang trả về một chuỗi văn bản (f"Danh sách sinh viên:...") thay vì trả về mảng dữ liệu. Điều này khiến 
# Frontend không thể đọc và hiển thị danh sách sinh viên lên màn hình
# Lỗi 2: sai chuẩn đặt tên: Đường dẫn /getStudents chứa động từ get là dư thừa vì phương thức @app.get đã mang ý nghĩa là "lấy" dữ liệu rồi.

# Sửa lỗi code :
from fastapi import FastAPI
app = FastAPI()
students = ["An", "Binh", "Cuong"]
@app.get("/students")
def get_students():
    return students