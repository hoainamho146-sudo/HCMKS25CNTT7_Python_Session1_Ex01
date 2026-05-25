# Phân tích lỗi:
# Các biến name_patient, age, symptom đang dùng sai vị trí khi print ra
# Chương trình vẫn chạy được, nhưng dữ liệu không phù hợp

# Sửa lỗi
print('--- HỆ THỐNG TIẾP NHẬN BỆNH NHÂN ---')
name_patient = input('Nhập tên bệnh nhân: ')
age = int(input('Mời bạn nhập tuổi: '))
symptom = input('Mời bạn nhập triệu chứng bệnh: ')

print('\n--- PHIẾU KHÁM BỆNH ---')
print('Tên bệnh nhân:', name_patient)
print('Tuổi:', age)
print('Triệu chứng:', symptom)