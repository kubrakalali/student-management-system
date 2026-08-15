import json

from student import Student

class StudentManager:
    def __init__(self):
        self.students=[]

    def add_student(self,student):
        if self.student_exists(student.get_student_id()):
           return False
    
        self.students.append(student) 
        return True

    def list_students(self):
        if len(self.students)==0:
            print("Kayıtlı öğrenci bulunamadı.")
            return
        print("\n========== Öğrenci Listesi ==========")
        for student in self.students:
            print(student)
            print("-"*30)

    
    def find_student(self,aranan_id):
        for student in self.students:
            if student.get_student_id()==aranan_id:
               print(f" Bulundu:\n Öğrencinin;\n"
                      f" Adı: {student.get_first_name()}\n"
                      f" Soyadı: {student.get_last_name()}\n"
                      f" Numarası: {student.get_student_id()}\n"
                      f" Bölümü: {student.get_department()}")
               return student
        
        print(f" {aranan_id} numaralı öğrenci sistemde kayıtlı değil.")
        return None

    def delete_student(self,aranan_id):
            student=self.find_student(aranan_id)
            if student is None:
                print(f"{aranan_id} numaralı öğrenci zaten bulunamadı.")
                return False 

            self.students.remove(student)
            ad_soyad = f"{student.get_first_name()} {student.get_last_name()}"
            print(f" {aranan_id} numaralı ({ad_soyad}) öğrenci silindi.")
            return True
            
    def save_to_json(self):
        student_list = []
        for student in self.students:
            student_list.append(student.to_dict())

        with open("data.json","w",encoding="utf-8")as file:
            json.dump(student_list, file, ensure_ascii=False, indent=4)
        print("Tüm öğrenci verileri data.json dosyasına başarıyla kaydedildi!")

    def load_from_json(self):
      try:
        with open("data.json","r",encoding="utf-8")as file:
            data=json.load(file)
       

        self.students=[]
        for student_data in data:
            student=Student(
                student_data["first_name"],
                student_data["last_name"],
                student_data["student_id"],
                student_data["department"],
            )
            
            for ders,puan in student_data["courses"].items():
                student.add_course(ders,puan)
            
            self.students.append(student)
        print("Öğrenciler başarıyla yüklendi.")

      except FileNotFoundError:
          print("Kayıtlı öğrenci bulunamadı.")
          self.students=[]

      except json.JSONDecodeError:
          print("JSON dosyası bozuk.")
          self.students=[]

    def student_exists(self,student_id):
        for student in self.students:
          if student.get_student_id()==student_id:
              return True
        
        return False

    def update_student(self,student_id):
        student=self.find_student(student_id)
        if student is None:
             return False

        print("Güncelleme için Öğrencinin;\n")
        new_first_name=input("yeni adını giriniz:")
        new_last_name=input("yeni soyadını giriniz:")
        new_department=input("yeni bölümünü giriniz:")
        
        student.set_first_name(new_first_name)
        student.set_last_name(new_last_name)
        student.set_department(new_department)

        print("Öğrenci bilgileri başarıyla güncellendi.")
        return True


