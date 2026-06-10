employee_list = [
    {'id': 101, 'name': 'minh', 'salary': 9.0}

]

while True :
    print("""
---- QUẢN LÝ NHÂN SỰ - STAFF MANAGER ----
1. Thêm nhân viên mới
2. Danh sách nhân viên
3. Xóa nhân viên khỏi hệ thống
4. Thoát chương trình
""")
    choice = input("Nhập chương trình (1-4): ")
    if choice == '1' :
        add_name = input("Nhập tên nhân viên: ").strip()
        if add_name == '' :
            print("Tên nhân viên không được để trống!")
        else :
            add_salary = float(input("Nhập mức lương nhân viên: ").strip())
            if add_salary <= 0 :
                print("Mức lương phải là số dương!")
            elif add_salary == '':
                print("Mức lương không được để trống!")
            else :
                for employee in employee_list :
                    new_employee = {
                    "id" : employee['id'] + 1,
                    "name" : add_name,
                    "salary" : add_salary,
                }
                print(f"Thêm nhân viên thành công! ID: {new_employee['id']}")
                employee_list.append(new_employee)

    elif choice == '2':
        if employee_list == [] :
            print("Chưa có dữ liệu nhân sự!")
        else :
            print("ID   | Tên nhân viên    | Mức lương")
            for employee in employee_list :
                print(f"{employee['id']}  | {employee['name']}           | {employee['salary']}")
    elif choice == '3':
        is_found = False
        check_id = int(input("Nhập id để xóa: ").strip())
        for employee in employee_list :
            if check_id == employee['id'] :
                employee_list.remove(employee)
                print(f"Đã xóa nhân viên ID {employee['id']} thành công!")
                is_found = True
            if is_found == False :
                print("Không tìm thấy nhân viên để xóa!")
    elif choice == '4':
        print("Thoát chương trình")
        break
    else :
        print("Vui lòng nhập lại(1-4)!")
        