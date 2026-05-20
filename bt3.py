for employee_number in range(1, 4):

    print(f"\n----- NHÂN VIÊN THỨ {employee_number} -----")

    employee_id = input("Nhập mã nhân viên: ")
    employee_name = input("Nhập họ và tên: ")
    department = input("Nhập phòng ban: ")

    if employee_id.strip() == "" or employee_name.strip() == "":
        print("\nLỗi: Mã nhân viên và Họ tên không được để trống!")
        continue

    print("\n===== PHIẾU HỒ SƠ ĐIỆN TỬ =====")
    print(f"Mã nhân viên : {employee_id}")
    print(f"Họ và tên    : {employee_name}")
    print(f"Phòng ban    : {department}")
    print("================================")

print("\nĐã hoàn tất nhập hồ sơ cho 3 nhân viên!")