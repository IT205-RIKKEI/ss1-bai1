# 1. Phân tích lỗi 
# Lỗi vì đã đặt các tên biến in ra ở sai vị trí dẫn đến in ra lộn xộn sai logic

# 2. sửa lỗi 
print('--- HỆ THỐNG TIẾP NHẬN BỆNH NHÂN ---');
name_patient = input('Nhập tên bệnh nhân : ');
age = int(input('Nhập tuổi bệnh nhân : '));
symptom = input('Nhập triệu chứng bệnh nhân : ');

print('-- PHIẾU KHÁM BỆNH --');
print('Tên bệnh nhân:', name_patient );
print('Tuổi:',age);
print('Triệu chứng:', symptom);