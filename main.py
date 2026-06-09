
raw_logs = []
processed_logs = []

def clean_log_data(input_string):
    global raw_logs
    translation_table = str.maketrans("", "", "!@#$")
    cleaned_string = input_string.translate(translation_table)
    raw_logs = [log.strip() for log in cleaned_string.split(';') if log.strip()]
    print(f"Đã làm sạch và lưu {len(raw_logs)} dòng log vào hệ thống.")

def filter_critical_logs():
    global raw_logs, processed_logs
    if not raw_logs:
        print("Chưa có dữ liệu log, vui lòng thực hiện chức năng 1")
        return
    
    processed_logs = [log for log in raw_logs if "ERROR" in log.upper() or "CRITICAL" in log.upper()]
    
    print("--- LỌC CẢNH BÁO ---")
    if processed_logs:
        print(f"Tìm thấy {len(processed_logs)} cảnh báo nguy hiểm:")
        for log in processed_logs:
            print(f"- {log}")
    else:
        print("Không tìm thấy cảnh báo nào.")

def mask_ip_addresses():
    global processed_logs
    if not processed_logs:
        print("Chưa có dữ liệu log, vui lòng thực hiện chức năng 1 hoặc 2")
        return

    masked_logs = []
    for log in processed_logs:
        parts = log.split()
        new_parts = []
        for part in parts:
            if '.' in part:
                ip_segments = part.split('.')
                if len(ip_segments) >= 4:
                    new_ip = ".".join(ip_segments[:2] + ["*", "*"])
                    new_parts.append(new_ip)
                else:
                    new_parts.append(part)
            else:
                new_parts.append(part)
        masked_logs.append(" ".join(new_parts))
    
    print("--- MÃ HÓA IP ---")
    print("Báo cáo log an toàn:")
    for i, log in enumerate(masked_logs, 1):
        print(f"{i}. {log}")
    return masked_logs

def run_system():
    while True:
        print("\n============= SECURITY LOG ANALYZER =============")
        print("1. Nhập và làm sạch dữ liệu Log thô")
        print("2. Lọc các Log cảnh báo mức độ cao (ERROR/CRITICAL)")
        print("3. Mã hóa địa chỉ IP (Masking)")
        print("4. Đóng hệ thống")
        choice = input("Chọn chức năng (1-4): ")

        if choice == '1':
            data = input("--- NẠP DỮ LIỆU LOG ---\nNhập chuỗi log thô (cách nhau bởi dấu ;): ")
            clean_log_data(data)
        elif choice == '2':
            filter_critical_logs()
        elif choice == '3':
            mask_ip_addresses()
        elif choice == '4':
            print("Kết thúc chương trình.")
            break
        else:
            print("Lựa chọn không hợp lệ.")

