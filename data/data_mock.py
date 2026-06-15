find_employee = lambda employee_list, id_to_find: next((index for index, value in enumerate(employee_list) if value["id"] == id_to_find), -1)
check_employee_in_that_list = lambda employee_list, id_to_find: any(employee["id"] == id_to_find for employee in employee_list)
attendance_book = [
    {"id": "NV01", "name": "Nguyễn Văn A", "times": ("08:30", "17:30")},
    {"id": "NV02", "name": "Trần Thị B", "times": ("09:30", None)}, # Đang làm việc, chưa chấm công ra
    {"id": "NV03", "name": "Lê Văn C", "times": ("10:15", "19:15")}
]