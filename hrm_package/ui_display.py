from tabulate import tabulate 

def check_the_time_out(time_out) -> str :
    if time_out is  None : 
        return "[Đang làm việc]"
    return time_out
def display_records(record):
    print("--- BẢNG CHẤM CÔNG ---")
    data = [
        [
            e["id"],
            e["name"],
            e["times"][0],
            check_the_time_out(e["times"][1]),
        ]
        for e in record
    ]
    header = ["MÃ NV", "TÊN NHÂN VIÊN", "GIỜ VÀO", "GIỜ RA"]
    print(tabulate(data, headers=header, tablefmt = "github"))