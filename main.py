def clean_log(input: str):
    global raw_logs
    
    remove_chars = "!@#$"
    
    translation_table = str.maketrans('','',remove_chars)

    clean_text = input.translate(translation_table)
    raw_logs = clean_text.split(';')
    print(f"Đã làm sạch và lưu {len(raw_logs)} vào hệ thống")
    
def filter_logs():
    global processed_logs
    if not raw_logs:
        print("Chưa có dữ liệu log, vui lòng thực hiện chức năng 1")
        return
    processed_logs = [log for log in raw_logs if "ERROR" in log.upper() or "CRITICAL" in log.upper()]
    if processed_logs:
        print("--- LỌC CẢNH BÁO ---")
        for log in processed_logs:
            print("-", log.strip())
    else:
        print("Không tìm thấy cảnh báo nguy hiểm.")

def mask_ip():
    if not processed_logs:
        print("Chưa có dữ liệu log, vui lòng thực hiện chức năng 1 hoặc 2")
        return
    masked = []
    for log in processed_logs:
        parts = log.split()
        new_parts = []
        for p in parts:
            if '.' in p:  # giả định đây là IP
                ip_parts = p.split('.')
                if len(ip_parts) == 4:
                    p = '.'.join(ip_parts[:2] + ['*', '*'])
            new_parts.append(p)
        masked.append(" ".join(new_parts))
    print("--- MÃ HÓA IP ---")
    for i, log in enumerate(masked, 1):
        print(f"{i}. {log}")
        
raw_logs = []

processed_logs = []

def main():
    print(" SECURITY LOG ANALYZER ".center(51, "="))
    print("1. Nhập và làm sạch dữ liệu log thô")
    print("2. Lọc các Log cảnh báo mức độ cao (ERROR/CRITICAL)")
    print("3. Mã hóa địa chỉ IP (Masking)")
    print("4. Đóng hệ thống")
    print("="*51)
    choice = input("Chọn chức năng (1-4): ")
    
    match choice:
        case "1":
            input_log = input("Nhập vào một đoạn log thô: ")

            clean_log(input_log)
        case "2":
            filter_logs()
        case "3":
            mask_ip
        case "4":
            print("\nĐã thoát chương trình!")
        case _:
            print("\nLựa chọn không hợp lệ!")
if __name__ == "__main__":
    main()