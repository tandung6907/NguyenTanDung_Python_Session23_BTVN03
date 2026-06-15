import math

def display_flight_schedule(flight_list):
    print("----- DANH SÁCH CHUYẾN BAY & HẬU CẦN -----")
    for index, flight in enumerate(flight_list, start=1):
        water_crates = math.ceil(flight["passengers"] / 10)
        print(f"{index}. Mã: {flight['flight_id']} | Khởi hành: {flight['depart_time']} | Số khách: {flight['passengers']:<3} | Dự phòng: {water_crates} thùng nước.")