from datetime import datetime, timedelta
def evaluate_flex_time(records):
    print("--- BẢNG DÁNH GIÁ PHI PHẠM ---")
    late_time = datetime.strptime("10:00", "%H:%M")
    for item in records:
        print(f"[NHÂN VIÊN - {item["id"]} - {item["name"]}]")
        time_in = datetime.strptime(item["times"][0], "%H:%M")
        if item["times"][1] is None:
            print("Nhân viên này chưa chấm công ra !")
            print()
            continue  
        time_out = datetime.strptime(item["times"][1], "%H:%M")
        if time_in > late_time:
            late_minutes = (time_in - late_time).total_seconds() / 60
            print(f"[{item["id"]}] - Vi phạm: Đến muộn {late_minutes} phút")
            print()
            continue 
        work_time = (time_out - time_in) / 3600
        if work_time < timedelta(hours=9):
            print(f"[{item["id"]}] - Vi phạm: Về sớm, chưa hoàn thành đủ 9 tiếng bù giờ")
            print()
            continue
        print(f"[{item["id"]}] - Hợp lệ: Hoàn thành ca làm việc")
        print()
        
            
        