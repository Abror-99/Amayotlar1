# def m(a, b, c):
#     return max(a, b, c)
# print(m(21, 12, 13))
#
# def raqam(nums):
#     total = 0
#     for i in nums:
#      total += i
#     return total
# print(raqam([8, 2, 3, 0, 7]))



# def raqam(nums):
#     total = 1
#     for i in nums:
#         total *= i
#     return total
# print(raqam([8,2,3,-1,7]))
#
# def raqam(son):
#     return son[::-1]
# print(raqam("1234abcd"))

# def hariflar(matin):
#     katta = 0
#     kichik = 0
#     for i in matin:
#         if i .isupper():
#             katta += 1
#         elif i .islower():
#             kichik += 1
#     print("Katta hariflar: ", katta)
#     print("Kichik hariflar: ", kichik)
# hariflar("The quick Brow Fox")

# def palindrom(soz):
#     if soz == soz [::-1]:
#         print("bu palindrom: ")
#     else:
#         print("bu palindrom emas: ")
# suz = input("soz kiriting: ")
# palindrom(suz)
#
# def sonlar(raqam):
#     for i in raqam:
#         if i % 15 == 0:
#            print(i)
# nums = [45,55,60,37,100,105,220,300]
# sonlar(nums)

# pul = float(input("Pul miqdorini kiriting: "))
# yil = float(input("Yil miqdorini kiriting: "))
# foiz = 0.10
# foiz_summasi = pul * foiz * yil
# jami = pul + foiz_summasi
# print("Foiz summasi:",foiz_summasi)
# print("Jami summasi:",jami )



# olmalar_soni = int(input("olmalar sonini kiriting: "))
# oquvchilar_soni = int(input("o'quvchilar sonini kiriting: "))
# nam= olmalar_soni // oquvchilar_soni
# qoldiq = olmalar_soni % oquvchilar_soni
# print(f"har biriga {nam} tadan olma to'g'ri keldi: ")
# print(f"savatda {qoldiq} ta olma qoldi : ")

# yosh = int(input("yoshingizni kiriting: "))
#
# if 0 <= yosh <= 18:
#     print("siz oqishingiz kerak!")
#
#
# elif 18 <= yosh  <= 50:
#     print("siz ishlashingiz kerak: ")
#
# elif 50 <= yosh  <= 59:
#     print("siz yaqinda nafaqaga chiqasiz: ")
#
# elif 59 <= yosh <= 90:
#     print("siz nafaqaxorsiz: ")
#
# elif 90 <= yosh <= 100:
#      print("siz qaxramon siz: ")
# else:
#     print("xatolik")

#

# ism = input("ismingizni kiriting: ")
# familya = input("Familyangizni kiriting: ")
# yosh = input("Yoshingizni kiriting: ")
# foydalanuvchi = [ism,familya,yosh ,'Yoshda']
#
# print("Foydalanuvchi Ma'lumotlari:", foydalanuvchi)
#
# sonlar = {
# 	"a": 10,
# 	"b": 25,
# 	"c": 15,
# 	"d": 30
# }
# yigindi = sum(sonlar.values())
#
# miqdor = len(sonlar)
#
# ortacha = yigindi / miqdor
#
# print("qiymatlar yig'indisi:" , yigindi)
# print("arfimetik o'rtacha:" , ortacha)

#
# dict1 = {"a" : 1,   "b" : 2}
# dict2 = {"c" : 3,    "d" : 4}
#
# dict3 = dict1.copy()
# dict3.update(dict2)
#
# print("Birlashtirilgan lug'at:",dict3)