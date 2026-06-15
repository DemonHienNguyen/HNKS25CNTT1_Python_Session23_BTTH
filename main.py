from hrm_package.ui_display import display_records
from hrm_package.attendance_logic import clock_in as add_employee, clock_out as fire_employ
from hrm_package.time_calc import evaluate_flex_time as calulate
from data.data_mock import attendance_book
def choose_menu() -> str:
    return f"""======== HỆ THỐNG CHẤM CÔNG RIKKEI (FLEX-TIME) ===
1. Xem bảng chấm công ngày
2. Chấm công Vào (Clock-in)
3. Chấm công Ra (Clock-out)
4. Đánh giá vi phạm
5. Thoát chương trình 
================================================= 
Chọn chức năng (1-5): """


def main() -> None:
    while True:
        try:
            choose = int(input(choose_menu()))
        except ValueError:
            print("Lựa chọn phải nhập là số !")
            continue 
        match choose:
            case 1:
                print()
                display_records(attendance_book)
                print()
            case 2:
                print()
                add_employee(attendance_book)
                print()
            case 3:
                print()
                fire_employ(attendance_book)
                print()
            case 4:
                print()
                calulate(attendance_book)
                print()
            case 5:
                print()
                print("Cảm ơn bạn đã tham gia Rikkei Dungeon!")
                print()
                break 
                
            case _:
                print("Chỉ được chọn chức năng từ [1 - 6]")
                
if __name__ == "__main__":
    main()                
        
