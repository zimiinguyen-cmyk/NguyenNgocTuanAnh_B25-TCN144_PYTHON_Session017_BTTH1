raw_logs = []
processed_logs = []


def clean_logs(input_text: str):
    cleaned_text = input_text
    for ch in "!@#$":
        cleaned_text = cleaned_text.replace(ch, "")
    logs = [log.strip() for log in cleaned_text.split(";") if log.strip()]
    return logs


def input_and_clean():
    global raw_logs
    print("--- NẠP DỮ LIỆU LOG ---")
    data = input("Nhập chuỗi log thô (cách nhau bởi dấu ;): ")
    raw_logs = clean_logs(data)
    print(f"Đã làm sạch và lưu {len(raw_logs)} dòng log vào hệ thống.")


def filter_logs():
    global processed_logs
    if not raw_logs:
        print("Chưa có dữ liệu log, vui lòng thực hiện chức năng 1")
        return
    processed_logs = [
        log for log in raw_logs
        if "error" in log.lower() or "critical" in log.lower()
    ]
    print("--- LỌC CẢNH BÁO ---")
    if processed_logs:
        print(f"Tìm thấy {len(processed_logs)} cảnh báo nguy hiểm:")
        for log in processed_logs:
            print("-", log)
    else:
        print("Không tìm thấy cảnh báo nào.")


def mask_ip(logs):
    result = []
    for log in logs:
        words = log.split()
        new_words = []
        for w in words:
            if w.count(".") == 3:
                parts = w.split(".")
                if len(parts) == 4:
                    w = parts[0] + "." + parts[1] + ".*.*"
            new_words.append(w)
        result.append(" ".join(new_words))
    return result


def encode_ip():
    global processed_logs
    if not raw_logs:
        print("Chưa có dữ liệu log, vui lòng thực hiện chức năng 1")
        return
    if not processed_logs:
        print("Chưa có dữ liệu cảnh báo, vui lòng thực hiện chức năng 2")
        return
    masked = mask_ip(processed_logs)
    print("--- MÃ HÓA IP ---")
    print("Báo cáo log an toàn:")
    for i, log in enumerate(masked, 1):
        print(f"{i}. {log}")
    return masked

def main():
    while True:
        print("""
============= SECURITY LOG ANALYZER =============
1. Nhập và làm sạch dữ liệu Log thô
2. Lọc các Log cảnh báo mức độ cao (ERROR/CRITICAL)
3. Mã hóa địa chỉ IP (Masking)
4. Đóng hệ thống
=================================================""")
        choice = input("Chọn chức năng (1-4): ")

        if choice == "1":
            input_and_clean()
        elif choice == "2":
            filter_logs()
        elif choice == "3":
            encode_ip()
        elif choice == "4":
            print("Đóng hệ thống...")
            break
        else:
            print("Lựa chọn không hợp lệ")
main()