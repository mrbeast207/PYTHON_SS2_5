patient_name = input("Nhập họ và tên bệnh nhân (Ví dụ: Nguyen Van A): ")
patient_age = int(input("Nhập tuổi bệnh nhân (Ví dụ: 25): "))
spo2_level = int(input("Nhập nồng độ oxy trong máu - SpO2 (%) (Ví dụ: 97): "))
heart_rate = int(input("Nhập nhịp tim (nhịp/phút) (Ví dụ: 80): "))
has_insurance = input(
    "Bạn có thẻ BHYT không? (Vui lòng chỉ gõ 'yes' hoặc 'no'): "
)
if spo2_level < 90 or heart_rate > 120:
    triage_result = "BAO DONG DO - Cap cuu khan"

elif (90 <= spo2_level <= 95) or (100 <= heart_rate <= 120):
    triage_result = "BAO DONG VANG - Theo doi sat"

else:
    triage_result = "XANH - Kham thuong"
basic_fee = 500000
if patient_age < 6 or patient_age >= 80:
    hospital_fee = 0
elif has_insurance == "yes":
    hospital_fee = basic_fee * 0.5
else:
    hospital_fee = basic_fee
print("\n===== THONG TIN BENH NHAN =====")
print("Ho va ten:", patient_name)
print("Tuoi:", patient_age)
print("SpO2:", spo2_level, "%")
print("Nhip tim:", heart_rate, "nhip/phut")
print("Co BHYT:", has_insurance)
print(triage_result)
print("So tien can dong:", hospital_fee, "VND")