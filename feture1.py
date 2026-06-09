def clean_log(input: str):
    global raw_logs
    
    remove_chars = "!@#$"
    
    translation_table = str.maketrans('','',remove_chars)

    clean_text = input_log.translate(translation_table)
    raw_logs = clean_text.split(';')
    print(f"Đã làm sạch và lưu {len(raw_logs)} vào hệ thống")

raw_logs = []

processed_logs = []

input_log = input("Nhập vào một đoạn log thô: ")

clean_log(input_log)