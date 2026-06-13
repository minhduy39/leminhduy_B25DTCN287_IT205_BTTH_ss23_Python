from hrm_package.ui_display import display_records as show_all_attendance
from hrm_package.attendance_logic import clock_in as process_clock_in, clock_out as process_clock_out
from hrm_package.time_calc import evaluate_flex_time as analyze_violations

attendance_book = [
    {"id": "NV01", "name": "Nguyễn Văn A", "times": ("08:30", "17:30")},
    {"id": "NV02", "name": "Trần Thị B", "times": ("09:30", None)}, 
    {"id": "NV03", "name": "Lê Văn C", "times": ("10:15", "19:15")}
]

def show_menu():
    """Hiển thị bảng menu chính cho người dùng lựa chọn"""
    print("=== HỆ THỐNG CHẤM CÔNG RIKKEI (FLEX-TIME) ===")
    print("1. Xem bảng chấm công ngày")
    print("2. Chấm công Vào (Clock-in)")
    print("3. Chấm công Ra (Clock-out)")
    print("4. Đánh giá vi phạm")
    print("5. Thoát chương trình")
    print("=================================================")

def main():
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()
        
        if choice == "1":
            show_all_attendance(attendance_book)
            
        elif choice == "2":
            print("\n--- CHẤM CÔNG VÀO ---")
            emp_id = input("Nhập mã nhân viên (ví dụ: NV04): ").strip().upper()
            if not emp_id:
                print("Lỗi: Mã nhân viên không được phép để trống!")
                continue
                
            name = input("Nhập tên nhân viên: ").strip()
            if not name:
                print("Lỗi: Tên nhân viên không được phép để trống!")
                continue
                
            clock_in_time = input("Nhập giờ vào (HH:MM): ").strip()
            
            success, msg = process_clock_in(attendance_book, emp_id, name, clock_in_time)
            print(msg + "\n")
            
        elif choice == "3":
            print("\n--- CHẤM CÔNG RA ---")
            emp_id = input("Nhập mã nhân viên: ").strip().upper()
            if not emp_id:
                print("Lỗi: Mã nhân viên không được phép để trống!")
                continue
                
            clock_out_time = input("Nhập giờ ra (HH:MM): ").strip()
            
            success, msg = process_clock_out(attendance_book, emp_id, clock_out_time)
            print(msg + "\n")
            
        elif choice == "4":
            analyze_violations(attendance_book)
            
        elif choice == "5":
            print("\nCảm ơn bạn đã tin tưởng sử dụng hệ thống. Chúc bạn một ngày làm việc vui vẻ!")
            print("Đang thoát chương trình...")
            break
            
        else:
            print("Cảnh báo: Lựa chọn không hợp lệ! Vui lòng chỉ nhập từ 1 đến 5.\n")

if __name__ == "__main__":
    main()