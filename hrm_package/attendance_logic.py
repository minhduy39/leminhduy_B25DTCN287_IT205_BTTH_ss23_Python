from datetime import datetime

def clock_in(attendance_book, emp_id, name, clock_in_str):
    """
    Thực hiện chức năng chấm công vào.
    Mã nhân viên (emp_id) bắt buộc phải là duy nhất.
    """
    for record in attendance_book:
        if record["id"] == emp_id:
            return False, f"Thất bại: Mã nhân viên '{emp_id}' đã tồn tại trong danh sách chấm công!"
            
    try:
        datetime.strptime(clock_in_str, "%H:%M")
    except ValueError:
        return False, "Thất bại: Định dạng thời gian vào không hợp lệ! Vui lòng nhập đúng định dạng HH:MM (VD: 08:30)."

    new_record = {
        "id": emp_id,
        "name": name,
        "times": (clock_in_str, None) 
    }

    attendance_book.append(new_record)
    return True, f"Thành công: Đã ghi nhận nhân viên {emp_id} - {name} chấm công vào lúc {clock_in_str}!"


def clock_out(attendance_book, emp_id, clock_out_str):
    """
    Thực hiện chức năng chấm công ra.
    Sẽ tiến hành ghi đè Tuple dữ liệu 'times' để cập nhật giờ ra.
    """
    target_record = None
    for record in attendance_book:
        if record["id"] == emp_id:
            target_record = record
            break
            
    if not target_record:
        return False, f"Thất bại: Không tìm thấy nhân viên nào có mã số '{emp_id}'!"

    try:
        datetime.strptime(clock_out_str, "%H:%M")
    except ValueError:
        return False, "Thất bại: Định dạng thời gian ra không hợp lệ! Vui lòng nhập đúng định dạng HH:MM (VD: 17:30)."

    clock_in_old, _ = target_record["times"]

    target_record["times"] = (clock_in_old, clock_out_str)
    
    return True, f"Thành công: Đã ghi nhận nhân viên {emp_id} - {target_record['name']} chấm công ra lúc {clock_out_str}!"