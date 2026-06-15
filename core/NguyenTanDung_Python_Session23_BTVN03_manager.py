import datetime

def check_duplicate_id(flight_id, flight_list):
    normalized_id = flight_id.strip().upper()
    for flight in flight_list:
        if flight["flight_id"] == normalized_id:
            return True
    return False

def add_new_flight(flight_list):
    print("----- TIẾP NHẬN CHUYẾN BAY MỚI -----")
    raw_id = input("Nhập mã chuyến bay: ")
    flight_id = raw_id.strip().upper()

    if check_duplicate_id(flight_id, flight_list):
        print(f">> Lỗi: Mã chuyến bay {flight_id} đã tồn tại trong hệ thống!")
        return

    try:
        passengers = int(input("Nhập số lượng hành khách: "))
    except ValueError:
        print(">> Lỗi: Số hành khách phải là số nguyên!")
        return

    depart_time_str = input("Nhập thời gian cất cánh (YYYY-MM-DD HH:MM:SS): ")
    try:
        datetime.datetime.strptime(depart_time_str, "%Y-%m-%d %H:%M:%S")
    except ValueError:
        print(">> Sai định dạng thời gian! Vui lòng nhập đúng chuẩn YYYY-MM-DD HH:MM:SS")
        return

    try:
        duration_min = int(input("Nhập số phút bay: "))
    except ValueError:
        print(">> Lỗi: Số phút bay phải là số nguyên!")
        return

    flight_list.append({
        "flight_id": flight_id,
        "passengers": passengers,
        "depart_time": depart_time_str,
        "duration_min": duration_min
    })
    print(f">> Thêm chuyến bay {flight_id} thành công!")