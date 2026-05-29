# Thông tin nhân viên ban đầu
employee = {
    "employee_id": "NV001",
    "full_name": "Nguyễn Văn An",
    "department": "Python Backend",
    "status": "probation"
}

#Lỗi

# Do trong Dictionary truy cập dữ liệu thông qua key nên 
# employee_id = employee[0] sai vì  trong Dictionary không tồn tại key 0 
# full_name = employee["name"] sai vì Dictionary không có key name

# Còn dòng employee["employee_status"] = "official" do trong Dictionary không có key nào nên
# mặc định là thêm mới key vào dic

# employee.append("base_salary", 15000000) sai vì
# append chỉ dùng được trong List còn Dic thì không

# del employee["team"] sai do
# không có key team trong dic

# Sửa
employee_id = employee["employee_id"]

full_name = employee["full_name"]

employee["status"] = "official"

employee["base_salary"] = 15000000

del employee["department"]

print("Mã nhân viên:", employee_id)
print("Họ tên nhân viên:", full_name)
print("Thông tin nhân viên sau xử lý:", employee)