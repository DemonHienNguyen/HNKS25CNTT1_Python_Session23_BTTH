from data.data_mock import check_employee_in_that_list as find, find_employee as find_the_employ
from datetime import datetime

def check_the_time_is_corect(time_str):
    try:
        result_time = datetime.strptime(time_str, "%H:%M")
    except ValueError:
        return None
    else:
        return result_time
def clock_in(records):
    while True:
        employee_id = input("Nhập mã nhân viên: ").strip().upper()
        if not employee_id:
            print("Mã nhân viên không được để trống !")
            continue 
        if find(records, employee_id): 
            print("Nhân viên này đã chấm công vào rồi !")
            continue 
        break 
    while True:
        employee_name = input("Nhập tên nhân viên:  ").strip()
        if not employee_name:
            print("Tên nhân viên không được để trống !")
            continue 
        break 
    while True:
        in_hour = check_the_time_is_corect(input("Nhập giờ vào (HH:MM): ").strip())
        if in_hour is None:
            print("Giờ vào không được để trống và giờ vào phải hợp lệ!")
            continue 
        break 
    records.append(
        {
            "id": employee_id,
            "name": employee_name,
            "times": (in_hour.strftime("%H:%M"), None)
        }
    )
    print(f">> Thành công: Đã ghi nhận  {employee_id} chấm công vào lúc {in_hour.strftime("%H:%M")} !")

def clock_out(records):
    while True:
        employee_id = input("Nhập mã nhân viên: ").strip().upper()
        if not employee_id:
            print("Mã nhân viên không được để trống !")
            continue 
        if not find(records, employee_id): 
            print("Nhân viên không tồn tại !")
            continue 
        break
    find_index = find_the_employ(records, employee_id)
    while True:
        out_hour = check_the_time_is_corect(input("Nhập giờ ra (HH:MM): ").strip())
        if out_hour is None:
            print("Giờ ra không được để trống và giờ vào phải hợp lệ!")
            continue 
        break 
    times_in = records[find_index]["times"][0]
    records[find_index].update(
        {
            "times": (times_in, out_hour.strftime("%H:%M"))
        }
    )
    print(f">> Thành công: Đã ghi nhận  {employee_id} chấm công RA vào lúc {out_hour.strftime("%H:%M")} !")