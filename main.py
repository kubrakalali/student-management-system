from student import Student
from manager import StudentManager

manager=StudentManager()
manager.load_from_json()

def get_valid_score():
   while True:
      try:
         score=int(input("Notunu giriniz:"))
      except ValueError:
         print("Not sayı olmalıdır.")
         continue

      if score <0 or score >100:
         print("Not 0 ile 100 arasında olmalıdır.")
         continue

      return score
   
while True:
    print("\n===== Student Management System =====")
    print("1. Öğrenci Ekle")
    print("2. Öğrenci Listele")
    print("3. Öğrenci Ara")
    print("4. Öğrenci Sil") 
    print("5. Öğrenci bilgilerini güncelle")
    print("6. Ders ekle")
    print("7. Ders sil")
    print("8. Ders notu güncelle")
    print("9. Öğrenci ortalamasını gör")
    print("10. Verileri Kaydet")
    print("11. Çıkış")
   

    secim=input("Seçiminiz:")

    if secim=="1":
       name=input("Öğrenin ismini giriniz:")
       surname=input("Öğrencinin soyadını giriniz:")
       number = input("Öğrenci numarası giriniz:")
       department=input("Öğrencinin bölümünü giriniz:")

       new_student=Student(name,surname,number,department)
       if manager.add_student(new_student):
        print("Öğrenci başarıyla eklendi.")
       else:
        print("Bu öğrenci numarası zaten kayıtlı.")

    elif secim== "2":
       manager.list_students()

    elif secim=="3":
       aranan_id=input("Aranacak öğrecinin numarasını giriniz:")
       manager.find_student(aranan_id)

    elif secim=="4":
       aranan_id=input("Silmek istediğiniz öğrenci numarasını giriniz: ")
       manager.delete_student(aranan_id)

    elif secim=="5":
       student_id= input("Bilgilerini güncellemek istediğiniz öğrencinin numarasını giriniz: ")
       manager.update_student(student_id)

    elif secim=="6":
       print("Öğrencinin;\n")
       student_id=input("Numarasını giriniz:")
       course_name=input("Ders adını giriniz:")
       score=get_valid_score()

       student=manager.find_student(student_id)

       if student is None:
         print("Öğrenci bulunamadı.")
         continue
       
       student.add_course(course_name,score)

    elif secim=="7":
       student_id=input("Öğrencinin numarasını giriniz:")
       student=manager.find_student(student_id)
       if student is None:
          print("Öğrenci bulunamadı.")
          continue
       
       silinecek_course=input("Silinecek dersi giriniz:")
       student.remove_course(silinecek_course)


    elif secim=="8":
       student_id=input("Öğrencinin numarasını giriniz:")
       student=manager.find_student(student_id)

       if student is None:
          print("Öğrenci bulunamadı.")
          continue

       course_name=input("Güncellenecek dersi giriniz:")

       new_score=get_valid_score()
       
       student.update_course_score(course_name,new_score)

    elif secim=="9":
      student_id=input("Öğrencinin numarasını giriniz:")
      student=manager.find_student(student_id)

      if student is None:
         print("Öğrenci bulunamadı.")
         continue
      ortalama=student.calculate_average()
      print(f"Öğrencinin not ortalaması: {ortalama:.2f}")
   
    elif secim == "10":
        manager.save_to_json()

    elif secim=="11":
      print("Programdan çıkılıyor... Görüşmek üzere!")
      break

    else:
     print("Geçersiz seçim. Lütfen 1-11 arasında bir değer giriniz.")

