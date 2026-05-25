#phân tích:
# input Họ tên học viên,tên khóa học,mã học viên,email
#ouput thông báo và dữ liệu
while True:
    Amount_of_register_student = int(input('Nhập số lượng sinh viên đăng ký: '))
    if Amount_of_register_student <= 0:
        print('số phiếu đăng ký không hợp lệ')
        break
    for i in range(Amount_of_register_student):
        print('======Nhập thông tin học sinh======')
        Student_name = input('Nhập tên học sinh: ')
        Course_name = input('Nhập tên khóa học: ')
        Student_id = input('Nhập mã học viên: ')
        if len(Student_id) < 5:
            print('Mã học viên không hợp lệ,Bỏ qua phiếu này')
            continue
    
        Student_email = input('Nhập email của học sinh: ')
        if Student_name == '' and Course_name == '' and Student_id == '' and Student_email == '':
            continue
        if '@' not in Student_email:
            print('Email không hợp lệ,Bỏ qua phiếu này')
        Shift = '_'
        print('====Phiếu sau khi chuẩn hóa====')
        print('Họ tên: ',Student_name.title().strip())
        print('Khóa học: ',Course_name.title().strip())
        print('Mã học viên: ',Student_id.upper().strip())
        print('Email: ',Student_email.lower().strip())
        print('Mã xác nhận: ',Student_id.strip().upper() + Shift.strip() +Course_name.strip().title())
        
    