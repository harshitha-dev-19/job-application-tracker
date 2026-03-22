import json
import os

valid_status=["Applied","Interview","Rejected","Offer"]
class JobTracker:
    def __init__(self, filename="jobs.json"):
        self.filename = filename
        self.jobs = []
        self.load_jobs()

    def load_jobs(self):
        if os.path.exists(self.filename):
            with open(self.filename, "r") as file:
                self.jobs = json.load(file)

    def save_jobs(self):
        with open(self.filename, "w") as file:
            json.dump(self.jobs, file, indent=4)

    def add_job(self):
        company = input("Enter company name: ")
        role = input("Enter role: ")

        while True:
          status = input("Enter status (Applied/Interview/Rejected/Offer): ").capitalize()
          if status in valid_status:
              break 
          else:
              print(f"Invalid status.Please choose from :{valid_status}")
              
        job = {
            "company": company,
            "role": role,
            "status": status
        }

        self.jobs.append(job)
        self.save_jobs()
        print(" Job added successfully!\n")

    def view_jobs(self):
        if not self.jobs:
            print("No job applications found.\n")
            return
        
        for index, j in enumerate(self.jobs, start=1):
            print(f"{index}. {j["company"]} - {j["role"]} - {j["status"]}")
        print()

    

    def update_job(self):
        self.view_jobs()
        if not self.jobs:
          print("No jobs available to update.")
          return

        while(True):
            try:
              choice = int(input("Enter job number to update: "))

              if 1 <= choice <= len(self.jobs):
               to_update= self.jobs[choice - 1]
               break
              else:
                print("Invalid job number.Try again...!")
            except ValueError:
                print("Please enter a valid number")
               

        print("\nWhat do you want to update?")
        print("1. Company")
        print("2. Role")
        print("3. Status")
        print("4. All")

        update_choice = input("Enter choice: ")

        
        if update_choice == "1" or update_choice == "4":
               new_company = input("Enter new company name: ").capitalize()
               to_update["company"] = new_company

        
        if update_choice == "2" or update_choice == "4":
               new_role = input("Enter new role: ").capitalize()
               to_update["role"] = new_role

        
        if update_choice == "3" or update_choice == "4":
               while True:
                new_status = input("Enter new status (Applied/Interview/Rejected/Offer): ").capitalize()
                if new_status in valid_status:
                    to_update["status"] = new_status
                    break
                else:
                    print(f" Invalid status. Choose from: {valid_status}")

        self.save_jobs()
        print(" Job updated successfully!\n")
            
            
                
    def delete_job(self):
        self.view_jobs()
        if not self.jobs:
            return

        try:
            choice = int(input("Enter job number to delete: "))
            if 1 <= choice <= len(self.jobs):
                deleted = self.jobs.pop(choice - 1)
                self.save_jobs()
                print(f" Deleted application for {deleted["company"]}.\n")
            else:
                print("Invalid job number.\n")
        except ValueError:
            print("Please enter a valid number.\n")

    def search_job(self):
        if not self.jobs:
            print("No jobs to search")   
            return
        else:

            print("Search by: 1.Company 2.Status")   
            choice=input("Enter choice : ") 

            results=[] 

            if choice == "1":
                com = input("Enter company name to search:").capitalize()

                for i in self.jobs:
                    if com in i["company"]:
                        results.append(i)

            if choice == "2":
                sta = input("Enter status to search: ").capitalize()
                if sta not in valid_status:
                    print("Invalid status...!")
                    return
                for  j in self.jobs:
                    if sta in j["status"]:
                        results.append(j)        
            else:
                print("Invalid choice...!")  
                return

            if not results:
                print("No jobs to match your criteria.")   

            else:
                for idx,k in enumerate(results,start=1):
                    print(f"{idx}.  {k["company"]}-{k["role"]}-{k["status"]}")        

   
    def show_statistics(self):
        if not self.jobs:
                print("No jobs to show statistics.")
                return
            
        total=len(self.jobs)
        applied=0
        interview=0
        offer=0
        rejected=0

        for i in self.jobs:
                if i["status"]=="Applied":
                    applied+=1
                elif i["status"]=="Interview":
                    interview+=1
                elif i["status"]=="Offer":
                    offer+=1
                elif i["status"]=="Rejected":
                    rejected+=1
                    
        print("===Job Statistics===")
        print(f"Total jobs:{total}")
        print(f"Applied:{applied}")
        print(f"Interview:{interview}")
        print(f"Offer:{offer}")
        print(f"Rejected:{rejected}")


def main():
    tracker = JobTracker()

    while True:
        print("==== Job Application Tracker ====")
        print("1. Add Job")
        print("2. View Jobs")
        print("3. Update Job")
        print("4. Delete Job")
        print("5. Search Job")
        print("6. Show statistics")
        print("7. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            tracker.add_job()
        elif choice == "2":
            tracker.view_jobs()
        elif choice == "3":
            tracker.update_job()
        elif choice == "4":
            tracker.delete_job()
        elif choice == "5":
            tracker.search_job()
        elif choice == "6":
            tracker.show_statistics()
        elif choice == "7":
            print("Good luck...!")
        else:
            print("Invalid choice. Try again.\n")


if __name__ == "__main__":
    main()