from fastapi import FastAPI
app = FastAPI()
students = [
    {"id": 1, "name": "An", "status": "active"},
    {"id": 2, "name": "Binh", "status": "inactive"},
    {"id": 3, "name": "Cuong", "status": "active"},
    {"id": 4, "name": "Dung", "status": "pending"}
]
@app.get("/students/active")
def get_active_students():
    active_students = []
    for student in students:
        if student["status"] == "active":
            active_students.append(student)
    if len(active_students) == 0:
        return {"message": "Không có sinh viên đang học","data": []}
    return {"message": "Danh sách sinh viên đang học","data": active_students}
# phân tích 
# input là danh sách sinh viên students bao gom id name và stauts
# output là khi gọi api sẽ trả về một đối tượng JSON gồm thông báo mess và data nếu không có sẽ báo lỗi
# Điều kiện dùng để xác định sinh viên đang học là status = active 
# các bước em sẽ nhận request và duyệt qua mảng students lọc các sinh viên có status bằng active sau đó in ra kq
