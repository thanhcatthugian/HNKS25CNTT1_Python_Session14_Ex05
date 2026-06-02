student_records = [
    {
        "student_id": "RA01",
        "name": "Nguyễn Văn Code",
        "current_points": 1500,
        "spent_points": 500,
        "refunded_points": 0,
        "multiplier": 1.0
    },
    {
        "student_id": "RA02",
        "name": "Trần Thị Bug",
        "current_points": 800,
        "spent_points": 1200,
        "refunded_points": 100,
        "multiplier": 1.5
    },
    {
        "student_id": "RA03",
        "name": "Lê Văn Fix",
        "current_points": 300,
        "spent_points": 0,
        "refunded_points": 0,
        "multiplier": 2.0
    }
]

def  display_statements(records):
    print("--- SAO KÊ ĐIỂM SỐ ---")
    for i in records:
        if i["current_points"] < 500:
            status = "Cần tích lũy thêm"
        elif i["current_points"] >= 500 and i["current_points"]<= 1500:
            status = "Thành viên tiềm năng"
        else:
            status = "Thành viên ưu tú"
        print(f"{records.index(i)+1}. Mã: {i["student_id"]} | Tên: {i["name"]} | Hiện có: {i["current_points"]} | Đã tiêu: {i["spent_points"]} | Hoàn trả: {i["refunded_points"]}| Hệ số: x{i["multiplier"]} | Trạng thái: {status}")


def find_stu_id(records):
    while True:
        found = False
        global find_id
        find_id = input("Nhập vào id sinh viên: ").strip().upper()
        if find_id == "":
            print("Không được nhập trống")
        else:
            for i in records:
                if find_id == i["student_id"]:
                    found = True
            if not found:
                return 1
            else:
                return 0
def redeem_rewards(records):
    if find_stu_id(records) == 1:
        print("Mã sinh viên không tồn tại")
    else:
        for i in records:
            if find_id == i["student_id"]:
                while True:
                    points = int(input("Nhập số điểm cần tiêu: "))
                    if points > i["current_points"]:
                        print("Số điểm không đủ")
                    elif points <= 0:
                        print("Số điểm cần phải là số dương")
                    else:
                        i["current_points"]-= points
                        i["spent_points"]+=points
                        print(f"Giao dịch thành công! {i["name"]} đã tiêu {points} điểm. Số dư còn lại: {i["current_points"]} điểm.")
                        break

def  appeal_score(records):
    if find_stu_id(records) == 1:
        print("Mã sinh viên không tồn tại")
    else:
        for i in records:
            if find_id == i["student_id"]:
                while True:
                    points = int(input("Nhập số điểm hoàn lại: "))
                    if points > i["current_points"]:
                        print("Số điểm đã tiêu không đủ")
                    elif points <= 0:
                        print("Số điểm cần phải là số dương")
                    else:
                        i["current_points"]+= points
                        i["spent_points"]-=points
                        i["refunded_points"]+=points
                        print(f"Hoàn điểm thành công! {i["name"]} được cộng lại {points} điểm.")
                        break

def activate_multiplier(records):
    if find_stu_id(records) == 1:
        print("Mã sinh viên không tồn tại")
    else:
        for i in records:
            if find_id == i["student_id"]:
                while True:
                    ratio = float(input("Nhập hệ số nhân mới (1.0 - 3.0): "))
                    if ratio < 1.0 or ratio > 3.0:
                        print("Hệ số phải là số thực (float) nằm trong khoảng từ 1.0 đến 3.0. Quá 3.0 không được phép (tránh lạm phát điểm).")
                    else:
                        i["multiplier"] = ratio
                        print(f">> Đã kích hoạt hệ số x{ratio} cho học viên {i["name"]}.")
                        break

def grade_assignment(records):
    if find_stu_id(records) == 1:
        print("Mã sinh viên không tồn tại")
    else:
        for i in records:
            if find_id == i["student_id"]:
                while True:
                    base_point = int(input("Nhập số điểm gốc đạt được: "))
                    if base_point <= 0: 
                        print("Điểm gốc cần phải là một số dương")
                    else:
                        true_point = base_point * i["multiplier"]
                        i["current_points"]+=true_point
                        print(f"Hệ số hiện tại của {i["name"]} là x{i["multiplier"]}. Điểm thực nhận: {true_point}.\n"
                              f">> Đã cộng {true_point} điểm vào tài khoản!"
                              )
                        break



while True:
    check_decision = input("===== HỆ THỐNG NGÂN HÀNG ĐIỂM SỐ RIKKEI ACADEMY =====\n"
                           "1. Hiển thị sao kê điểm số\n"
                           "2. Đổi điểm lấy phần thưởng\n"
                           "3. Phúc khảo bài thi (Hoàn điểm)\n"
                           "4. Kích hoạt (Hệ số nhân điểm)\n"
                           "5. Chấm bài (thêm điểm)\n"
                           "6. Thoát chương trình\n"
                           "=====================================================\n"

                           "Chọn chức năng (1-6): "
                           ).strip()
    if check_decision == "":
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
    elif check_decision.isalpha():
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
    else:
        decision  = int(check_decision)
        match decision:
            case 1:
                if len(student_records) <= 0:
                    print("Hệ thống chưa có dữ liệu sinh viên.")
                else:
                    display_statements(student_records)
            case 2:
                if len(student_records) <= 0:
                    print("Hệ thống chưa có dữ liệu sinh viên.")
                else:
                    redeem_rewards(student_records)
            case 3:
                if len(student_records) <= 0:
                    print("Hệ thống chưa có dữ liệu sinh viên.")
                else:
                    appeal_score(student_records)
            case 4:
                if len(student_records) <= 0:
                    print("Hệ thống chưa có dữ liệu sinh viên.")
                else:
                    activate_multiplier(student_records)
            case 5:
                if len(student_records) <= 0:
                    print("Hệ thống chưa có dữ liệu sinh viên.")
                else:
                    grade_assignment(student_records)
            case 6:
                print("Cảm ơn bạn đã sử dụng hệ thống!")
                break
            case _:
                print("Lựa chọn không hợp lệ, vui lòng nhập lại!")