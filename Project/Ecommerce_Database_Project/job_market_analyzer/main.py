jobs=[   
    
     {
    "job_id": 101,
    "title": "Data Analyst",
    "company": "ABC Technologies",
    "city": "Hyderabad",
    "salary": 600000,
    "skills": ["Python","SQL","Excel"]},

    {"job_id": 102,
    "title": "data science",
    "company": "wipro",
    "city": "bangalore",
    "salary": 900000 ,
    "skills": ["numpy ","pandas","power bi"]  },        


     {"job_id": 103,
         "title": "front end developer",
         "company": "infosys",
         "city": "noida",
         "salary": 80000 ,
         "skills": ["html ","css","javascript"]  },  ]  



def get_jobs_by_city(city):
    for job in jobs:
        if job["city"].lower() == city.lower() :
            print("Job title :",job["title"]) 
            print("salary:", job["salary"])



def get_jobs_by_skill(skills):
    for job in jobs:
        for job_skill in job["skills"]:
            if job_skill.strip().upper() == skills.strip().upper():
                print("Job title:", job["title"])
                print("Salary:", job["salary"])
                break



def get_jobs_by_salary(min_salary):
    for job in jobs:
        if job["salary"] >= min_salary:
            print("Job title:", job["title"])
            print("Salary:", job["salary"])

def get_jobs_by_salary_and_skills(skills,salary):
    for job in jobs:
        for job_skill in job["skills"]:
            if (job_skill.strip().upper() == skills.strip().upper() and job["salary"] >= salary):
             

                print("Job title:", job["title"])
                print("Salary:", job["salary"])
                break

def get_jobs_by_city_and_salary(city, salary):
    for job in jobs:
        
            if (job["city"].strip().lower()==city.strip().lower() 
            and job["salary"] >= salary):
                print("Job title:", job["title"])
                print("Salary:", job["salary"])
                


def count_jobs_by_city(city) :
    count = 0
    for job in jobs:
         if job["city"].strip().lower() == city.strip().lower():
          count += 1
    
    print("Total jobs in", city, ":", count)

def count_jobs_by_skill(skill):
    count = 0

    for job in jobs:
        for job_skill in job["skills"]:
            if job_skill.strip().lower() == skill.strip().lower():
                count += 1
                break

    print("Total jobs requiring", skill, ":", count)

def get_highest_paying_job():
    highest_salary = 0
    highest_paying_job = None
    for job in jobs:
        if job["salary"] > highest_salary:
            highest_salary = job["salary"]
            highest_paying_job = job
    if highest_paying_job:
       
        print("Title:", highest_paying_job["title"])
        print("Company:", highest_paying_job["company"])
        print("Salary:", highest_paying_job["salary"])
    else:
        print("No jobs available.")


def calculate_average_salary():
    total_salary = 0
    count = 0
    for job in jobs:
        total_salary += job["salary"]
        count += 1
    if count > 0 :
        average_salary = total_salary / count
        print("Average Salary:", average_salary)
    else:
        print("no jobs available ")

def count_jobs_by_company():
    company_count = {}
    for job in jobs:
        company = job["company"]
        if company in company_count:
            company_count[company] += 1
        else:
            company_count[company] = 1
    for company, count in company_count.items():
        print("Company:", company, "Total Jobs:", count)    
     

def get_highest_paying_company():
    company_salary = {}
    company_count = {}

    for job in jobs:
        company = job["company"]
        salary = job["salary"]

        if company in company_salary:
            company_salary[company] += salary
            company_count[company] += 1
        else:
            company_salary[company] = salary
            company_count[company] = 1

    highest_average = 0
    highest_paying_company = None

    for company in company_salary:
        average_salary = company_salary[company] / company_count[company]

        if average_salary > highest_average:
            highest_average = average_salary
            highest_paying_company = company

    if highest_paying_company:
        print("Highest Paying Company:", highest_paying_company)
        print("Average Salary:", highest_average)
    else:
        print("No jobs available.")



def generate_job_summary():

    if not jobs:
        print("No jobs available.")
        return

    total_jobs = len(jobs)

    # Count unique companies
    companies = set()

    # Calculate salary details
    total_salary = 0
    highest_job = jobs[0]
    lowest_job = jobs[0]

    for job in jobs:
        companies.add(job["company"])

        total_salary += job["salary"]

        if job["salary"] > highest_job["salary"]:
            highest_job = job

        if job["salary"] < lowest_job["salary"]:
            lowest_job = job

    average_salary = total_salary / total_jobs

    # Display summary
    print("\n========== JOB MARKET ANALYZER ==========")

    print("Total Jobs:", total_jobs)
    print("Total Companies:", len(companies))

    print("\nHighest Paying Job:")
    print("Title:", highest_job["title"])
    print("Company:", highest_job["company"])
    print("Salary:", highest_job["salary"])

    print("\nLowest Paying Job:")
    print("Title:", lowest_job["title"])
    print("Company:", lowest_job["company"])
    print("Salary:", lowest_job["salary"])

    print("\nAverage Salary:", average_salary)

    print("=========================================")



def menu ():
   
    while True:
        print("\n========== JOB MARKET ANALYZER ==========")
        print("1. Display all jobs")
        print("2. Search jobs by city")
        print("3. Search jobs by skill")
        print("4. Filter jobs by salary")
        print("5. Filter jobs by skill and salary")
        print("6. Filter jobs by city and salary")
        print("7. Count jobs by city")
        print("8. Count jobs by skill")
        print("9. Find highest-paying job")
        print("10. Calculate average salary")
        print("11. Count jobs by company")
        print("12. Find highest-paying company")
        print("13. Generate job summary")
        print("14. Exit")
        print("=========================================")

        choice = input("Enter your choice: ")
        if choice == "1":
            for job in jobs:
                print("Job ID:", job["job_id"])
                print("Title:", job["title"])
                print("Company:", job["company"])
                print("City:", job["city"])
                print("Salary:", job["salary"])
                print("Skills:", job["skills"])
                print("-------------------------")
        elif choice == "2":
            city = input("Enter city: ")
            get_jobs_by_city(city)

        elif choice == "3":
            skill = input("Enter skill: ")
            get_jobs_by_skill(skill)
        elif choice == "4":
            salary = int(input("Enter minimum salary: "))
            get_jobs_by_salary(salary)
        elif choice == "5":
            skill = input("Enter skill: ")
            salary = int(input("Enter minimum salary: "))
            get_jobs_by_salary_and_skills(skill, salary)

        elif choice == "6":
            city = input("Enter city: ")
            salary = int(input("Enter minimum salary: "))
            get_jobs_by_city_and_salary(city, salary)

        elif choice == "7":
            city = input("Enter city: ")
            count_jobs_by_city(city)

        elif choice == "8":
            skill = input("Enter skill: ")
            count_jobs_by_skill(skill)

        elif choice == "9":
            get_highest_paying_job()

        elif choice == "10":
            calculate_average_salary()

        elif choice == "11":
            count_jobs_by_company()

        elif choice == "12":
            get_highest_paying_company()

        elif choice == "13":
            generate_job_summary()

        elif choice == "14":
            print("Thank you for using Job Market Analyzer!")
            break
        else:
            print("Invalid choice! Please try again.")

menu()



    


