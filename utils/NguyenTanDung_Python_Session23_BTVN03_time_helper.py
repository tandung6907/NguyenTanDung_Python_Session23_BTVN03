import datetime

def calculate_eta(flight_list):
    print("----- TÍNH TOÁN THỜI GIAN HẠ CÁNH (ETA) -----")
    target_id = input("Nhập mã chuyến bay cần tính: ").strip().upper()

    target_flight = None
    for flight in flight_list:
        if flight["flight_id"] == target_id:
            target_flight = flight
            break

    if target_flight is None:
        print(f">> Không tìm thấy chuyến bay {target_id} trong hệ thống!")
        return

    depart_time = datetime.datetime.strptime(target_flight["depart_time"], "%Y-%m-%d %H:%M:%S")
    eta = depart_time + datetime.timedelta(minutes=target_flight["duration_min"])

    print(f"-> Chuyến bay {target_id} cất cánh lúc: {depart_time.strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"-> Thời gian hạ cánh dự kiến (ETA): {eta.strftime('%Y-%m-%d %H:%M:%S')}")