

# Kiểu dữ liệu đầu vào cho mã nhân viên , họ và tên nhân viên , phòng ban công tác là kiểu dữ liệu str ( chuỗi )
# Giải pháp cách sử dụng vòng lặp cho hiệu quả , đề bài yêu cầu chỉ cho nhập đúng 3 lần và không hiển thị các dữ liệu trống và khoảng trắng
# Thì trước tiên mình phải tạo một biến là = 0 để xác định số lần nhập , nếu nhập xong và hiện thị ok thì tính là 1 lần nhập
# thì mình sẽ cộng dồn giá trị 0 đấy , nếu nó lớn hơn 3 thì sẽ ko thỏa mãn điệu kiện của vòng lặp while

# Bắt đầu chương trình
# Lặp 3 lần:
#     Nhập mã nhân viên
#     Nhập họ tên nhân viên
#     Nhập phòng ban
#     Nếu mã nhân viên rỗng
#        HOẶC họ tên rỗng:
#            In thông báo lỗi
#     Ngược lại:
#            In phiếu hồ sơ điện tử
# Kết thúc vòng lặp
# In thông báo hoàn thành
# Kết thúc chương trình


number = 1

while number <= 3:

    print(f'------------EMPLOYEE {number} --------------')
    
    # Nhập dữ liệu bạn muốn nhập , tạo bằng các biến được gán sau đó là thẻ input
    id_employee = input('Nhập mã nhân viên:')
    name_employee = input('Nhập họ và tên nhân viên:')
    contact = input('Nhập phòng ban công tác')


    # Kiểm tra những bẫy lỗi thường gặp như lỗi khoảng trắng và lỗi tự động bấm enter rồi else là in ra phiếu nếu hợp lệ
    if ( id_employee == '' or name_employee == '' or contact == ''):
        print('[CẢNH BÁO] Dữ liệu tên hoặc mã không hợp lệ! Hủy bỏ tạo hồ sơ cho nhân viên này.')
    else:
        print('--- PHIẾU HỒ SƠ ---')
        print('Mã nhân viên:' , id_employee)
        print('Họ và tên nhân viên:' , name_employee)
        print('Phòng ban công tác:', contact)
        print('------------------------------------')

    number = number + 1








