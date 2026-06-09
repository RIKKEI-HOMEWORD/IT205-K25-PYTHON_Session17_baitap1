raw_logs = []

processed_logs = []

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