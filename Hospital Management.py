import mysql.connector
class HospitalManagement:
    def __init__(self):
        try:
            self.con=mysql.connector.connect(user="root",password="root",host="localhost",database="hospital_management")
            print("Connection Success")
        except:
            print("Connection Failed")
    def register(self,patient_name,age,phone,department,doctor_name,appointment_date):
        try:
            if age<=0:
                print("Age Must be Positive")
                return
            query="insert into patients (patient_name,age,phone,department,doctor_name,appointment_date)values(%s,%s,%s,%s,%s,%s)"
            data=(patient_name,age,phone,department,doctor_name,appointment_date)
            c=self.con.cursor()
            c.execute(query,data)
            self.con.commit()
            print("Patient Registered")
        except Exception as e:
            print("Patient Registration Failed",e)
    def appointment(self):
           try:
               c=self.con.cursor()
               query="select * from patients"
               c.execute(query,)
               records=c.fetchall()
               if records:
                   for i in records:
                       print("Patient ID:", i[0])
                       print("Patient Name:",i[1])
                       print("Patient Age:",i[2])
                       print("Patient Phone:",i[3])
                       print("Department",i[4])
                       print("Doctor Name",i[5])
                       print("Appointment Date",i[6])
               else:
                    print("No Records Found")
           except Exception as e:
               print("Failed to Retrieve Records",e)
    def serach(self,id):
        try:
            c = self.con.cursor()
            query="select * from patients where patient_id=%s"
            data=(id,)
            c.execute(query,data)
            records=c.fetchone()
            if records:
                print(records)
            else:
                print("No Records Found")
        except Exception as e:
            print("Failed to Search Patient",e)

    def update(self,id,appointment_date):
        try:
            c = self.con.cursor()
            query="update patients set appointment_date=%s where patient_id=%s"
            data=(appointment_date,id)
            c.execute(query,data)
            self.con.commit()
            if c.rowcount>0:
                print("Date Changed")
            else:
                print("Mo Record Found")
        except Exception as e:
            print("Failed to Update the Date",e)
    def delete(self,id):
        try:
            c=self.con.cursor()
            query="delete from patients where patient_id=%s"
            data=(id,)
            c.execute(query,data)
            self.con.commit()
            if c.rowcount > 0:
                print("Patient Deleted")
            else:
                print("Mo Record Found")
        except Exception as e:
            print("Failed to Delete",e)
    def summary(self):
        try:
            c=self.con.cursor()
            query = "select count(*) from patients"
            c.execute(query)
            total = c.fetchone()
            print("Total Number of Patients:", total)
            query = "select avg(age) from patients"
            c.execute(query)
            avg_age = c.fetchone()
            print("Average Age of Patients:", avg_age)
            query = "select department,count(*) from patients group by department"
            c.execute(query)
            count=c.fetchone()
            print("Total Number of Patients in Each Department",count)
        except Exception as e:
            print("Failed to Retrieve the Summary",e)

p=HospitalManagement()
while(1):
    print("1. Register Patient")
    print("2. View  Appointments")
    print("3. Search Patient")
    print("4. Update Appointment Date")
    print("5. Delete Patient Record")
    print("6. Department Summary")
    print("7. Exit")
    choice=int(input("Enter the Choice: "))
    if choice==1:
        patient_name=input("Enter the Patient Name: ")
        age=int(input("Enter the Age: "))
        phone=input("Enter the Phone Number: ")
        department=input("Enter the Department: ")
        doctor_name=input("Enter the Doctor Name: ")
        appointment_date=input("Enter the Appointment Date: ")
        p.register(patient_name,age,phone,department,doctor_name,appointment_date)
    elif choice==2:
        p.appointment()
    elif choice==3:
        i=int(input("Enter the Patient Id: "))
        p.serach(i)
    elif choice==4:
        i=int(input("Enter the Patient Id: "))
        date=input("Enter the New Date: ")
        p.update(i,date)
    elif choice==5:
        i=int(input("Enter the Patient Id: "))
        p.delete(i)
    elif choice==6:
        p.summary()
    elif choice==7:
        exit()
    else:
        print("Invalid Choice")




