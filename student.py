class Student:
    def __init__(self,first_name,last_name,student_id,department):
        self.__first_name=first_name
        self.__last_name=last_name
        self.__student_id=student_id
        self.__department=department
        self.__courses={}

    def add_course(self,course_name,score):
        self.__courses[course_name]=score
        print(f"{course_name} dersi {score} notu ile eklendi.")

    def calculate_average(self):
        if len(self.__courses) == 0:
          print("Ders eklenmedi.")
          return None

        toplam = sum(self.__courses.values())
        ort = toplam / len(self.__courses)
        return ort

    def __str__(self):
        return f"Öğrencinin; \n Adı:{self.__first_name}\n Soyadı:{self.__last_name}\n Numarası:{self.__student_id}\n Bölümü:{self.__department} \n Notları:{self.__courses}"


    def get_first_name(self):
        return self.__first_name
    
    def get_last_name(self):
        return self.__last_name 
    
    def get_student_id(self):
        return self.__student_id

    def get_department(self):
        return self.__department

    def to_dict(self):
        return {
            "student_id": self.__student_id,
            "first_name": self.__first_name,
            "last_name": self.__last_name,
            "department": self.__department,
            "courses": self.__courses}

    def set_first_name(self,first_name):
        self.__first_name=first_name
    def set_last_name(self,last_name):
        self.__last_name=last_name
    def set_department(self,department):
        self.__department=department

    def remove_course(self,silinecek_course):
        if silinecek_course not in self.__courses:
            print("Bu ders kaydı bulunamadı.")
            return False
    
        del self.__courses[silinecek_course]
        print(f"{silinecek_course} dersi başarıyla silindi.")
        return True
    
    def update_course_score(self, course_name,new_score):
        if course_name not in self.__courses:
            print("Bu ders kaydı bulunamadı.")
            return False 
        self.__courses[course_name] = new_score
        print(f"{course_name} dersinin notu {new_score} olarak güncellendi.")
        return True
        
       
    

        


