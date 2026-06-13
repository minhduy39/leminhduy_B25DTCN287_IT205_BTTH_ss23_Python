from datetime import datetime

def evaluate_flex_time(attendance_book):
    """
    Đánh giá trạng thái làm việc của toàn bộ nhân viên có đủ giờ Vào/Ra.
    Luật Flex-time:
    - Nếu Giờ vào > 10:00 -> Vi phạm: Đến muộn quá 90 phút.
    - Nếu Giờ vào <= 10:00, nhưng tổng thời gian làm việc (Giờ Ra - Giờ Vào) < 9 tiếng -> Vi phạm: Về sớm, chưa hoàn thành đủ 9 tiếng.
    - Ngược lại -> Hợp lệ: Hoàn thành ca làm việc.
    """
    print("\n" + "="*15 + " KẾT QUẢ ĐÁNH GIÁ VI PHẠM (FLEX-TIME) " + "="*15)
    evaluated_count = 0
    
    for record in attendance_book:
        clock_in_str, clock_out_str = record["times"]
        
        if clock_in_str and clock_out_str:
            evaluated_count += 1
            emp_id = record["id"]
            emp_name = record["name"]
            
            in_time = datetime.strptime(clock_in_str, "%H:%M")
            out_time = datetime.strptime(clock_out_str, "%H:%M")
            limit_time = datetime.strptime("10:00", "%H:%M")
            if in_time > limit_time:
                print(f"{emp_id} - {emp_name}: Vi phạm - Đến muộn quá 90 phút (Giờ vào thực tế: {clock_in_str}).")
            else:
                duration_hours = (out_time - in_time).total_seconds() / 3600.0
                
                if duration_hours < 9.0:
                    print(f"{emp_id} - {emp_name}: Vi phạm - Về sớm, chưa hoàn thành đủ 9 tiếng bù giờ (Mới làm: {duration_hours:.1f} tiếng).")
                else:
                    print(f"{emp_id} - {emp_name}: Hợp lệ - Hoàn thành ca làm việc ({duration_hours:.1f} tiếng).")
                    
        else:
            print(f"{record['id']} - {record['name']}: Bỏ qua - Nhân viên đang trong ca làm việc (Chưa checkout).")

    if evaluated_count == 0:
        print("Thông báo: Hiện tại chưa có nhân viên nào đủ điều kiện (có cả giờ vào và giờ ra) để thực hiện đánh giá.")
        
    print("=" * 68 + "\n")