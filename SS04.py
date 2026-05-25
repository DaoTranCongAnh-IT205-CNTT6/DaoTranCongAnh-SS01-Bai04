# phân tích và đề xuất giải pháp
# phân tích input: mã bệnh nhân (str), nhiệt độ cơ thể (float), nhịp tim (int) 
# các giải pháp ép dữ liệu: ép ngay khi nhập và ép sau khi nhập
# giải pháp ép ngay khi nhập: sử dụng hàm ép dữ liệu ngay trong câu lệnh input, vì y tế là lĩnh vực đặc thù nên cần phải đảm bảo dữ liệu nhập vào đúng định dạng, 
# nếu không sẽ ảnh hưởng đến việc chẩn đoán và điều trị bệnh nhân, và việc ép dữ liệu ngay khi nhập sẽ giúp giảm thiểu lỗi 
# và đảm bảo tính chính xác của dữ liệu.

print('-- nhập chuẩn hóa dữ liệu --')
id_patient = input('Nhập mã số bệnh nhân: ')
temperature = float(input('Nhập nhiệt độ cơ thể bệnh nhân: '))
heart_rate = int(input('Nhập nhịp tim bệnh nhân: '))

print('-- kết quả chuẩn hóa dữ liệu --')
print('Mã số bệnh nhân:', id_patient)
print('Nhiệt độ cơ thể:', temperature)
print('Nhịp tim:', heart_rate)

print('kiểm tra - kiểu dữ liệu của nhiệt độ cơ thể là: ', type(temperature))
print('kiểm tra - kiểu dữ liệu của nhịp tim là: ', type(heart_rate))