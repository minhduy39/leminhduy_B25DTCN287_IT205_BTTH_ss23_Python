from tabulate import tabulate

def display_records(attendance_book):
    headers = ["Mã NV", "Tên Nhân Viên", "Giờ Vào", "Giờ Ra"]
    table_data = []
    
    for record in attendance_book:
        clock_in, clock_out = record["times"]
        display_clock_out = clock_out if clock_out is not None else "[Đang làm việc]"
        
        table_data.append([
            record["id"], 
            record["name"], 
            clock_in, 
            display_clock_out
        ])
    
    print("--- BẢNG CHẤM CÔNG ---")
    print(tabulate(table_data, headers=headers, tablefmt="grid"))