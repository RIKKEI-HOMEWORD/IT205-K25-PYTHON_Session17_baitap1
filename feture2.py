raw_logs = []

processed_logs = []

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