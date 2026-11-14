create table employees (
employee_id	    INT	            PRIMARY key,
employee_name	VARCHAR(100)	NOT null,
age	            INT	            CHECK (age >= 18),
email	        VARCHAR(100)    unique,
department	    VARCHAR(50),	
salary	        NUMERIC(10,2)	CHECK (salary > 0),
joining_date	DATE	        DEFAULT CURRENT_DATE

);

create table departments(
department_id	INT	            PRIMARY key,
department_name	VARCHAR(100)	NOT null  unique,
location	    VARCHAR(100),	
annual_budget	NUMERIC(12,2)	CHECK (annual_budget > 0)

);

insert into departments(department_id,department_name,location,annual_budget)
values (1,'IT'	,'Hyderabad',	5000000),
	(2,'HR'	,   'Bangalore'	,2500000),
	(3,'Finance'	,'Mumbai'	,3500000),
	(4,'Marketing'	,'Delhi',	3000000);

INSERT INTO employees
(employee_id, employee_name, age, email, department, salary, joining_date)
VALUES
(101, 'Aditya', 26, 'aditya@gmail.com', 'IT', 60000, '2024-01-15'),
(102, 'Rahul', 24, 'rahul@gmail.com', 'HR', 45000, '2023-06-10'),
(103, 'Priya', 28, 'priya@gmail.com', 'Finance', 75000, '2022-03-20'),
(104, 'Neha', 25, 'neha@gmail.com', 'Marketing', 50000, '2024-08-01'),
(105, 'Amit', 30, 'amit@gmail.com', 'IT', 85000, '2021-11-12');




select * from employees
select * from departments

alter table employees add  department_id int ;

ALTER TABLE employees
ADD CONSTRAINT fk_employee_department
FOREIGN KEY (department_id)
REFERENCES departments (department_id);
update  employees  set department_id = 1 where employee_name = 'Aditya';
update employees  set department_id = 2 where employee_name = 'Rahul';
update employees  set department_id = 3 where employee_name = 'Priya';
update employees  set department_id = 4 where employee_name = 'Neha';

alter  table employees drop constraint fk_employee_department ;

alter table employees add constraint fk_employee_department
foreign key (department_id) references departments (department_id)
on update cascade 
on delete restrict ;
delete from departments where department_id = 1 ;

update departments set department_id = 1 where department_id = 10;

select UPPER(employee_name) from employees ;
select LOWER(email ) from employees ;
select Length(employee_name) as name_length ,
TRIM(employee_name ) as clean_name from employees;

SELECT CONCAT(employee_name, ' in ', department) AS employee_details
FROM employees;

select replace(department,'It','technology') as updated_department from employees;

select substring(employee_name from 1 for 3) as short_name from employees;

select 
    employee_name,
         EXTRACT(Year From joining_date) as joining_year , 
         EXTRACT(Month From joining_date) as joining_month 
    from employees
    where extract(year from joining_date) = 2024;
 select joining_date from employees where joining_date > date  '01-01-2024';

--Mathematical functions in PostgreSQL
  --round, abs, ceil ,floor
select employee_name,round(salary) as rounded_salary from employees;

select employee_name, abs(salary -60000) as salary_difference from employees;

select employee_name , ceil(salary/10000.0) as salary_level  from employees;
select employee_name , floor(salary/11556) as floor_salary from employees ;

--examples of subqueries
--  Normal subquery: The inner query can execute independently of the outer query.
select employee_name
from employees 
where salary =(
      select max(salary) from employees
);

select employee_name,salary from employees 
where salary >(
    select avg(salary) as total_salary from employees 
);
select employee_name,salary from employees 
where salary <(
    select avg(salary) as total_salary from employees 
);
select employee_name,salary, department  from employees 
where salary =(
    select max(salary) as maxmimum_salary from employees 
);
select employee_name,salary, department  from employees 
where salary =(
    select min(salary)  from employees 
);
select employee_name, department  from employees 
where department in (
    select department_name from departments 
    where location = 'Mumbai'
);
select employee_name, department  from employees 
where department not  in (
    select department_name from departments 
    where location = 'Mumbai'
);

select employee_name, salary from employees 
where salary > all (
     select salary from employees where 
     department = 'HR'
);
select employee_name, salary from employees 
where salary > any (
     select salary from employees where 
     department = 'HR'
);
-- Correlated subquery: The inner query depends on a value from the outer query.
select employee_name,salary,department from employees e
where salary < (
   select avg(salary) from employees 
   where department = e.department
);
select employee_name,salary,department from employees e
where salary = (
   select max(salary) from employees 
   where department = e.department
);
select employee_name,salary,department from employees 
where salary > (
    select avg(salary) from employees )
    and department in (
      select department_name from departments
      where location = 'Hyderabad'
    
    );
SELECT employee_name, salary, department
FROM employees
WHERE salary > 50000
AND department IN (
    SELECT department_name
    FROM departments
    WHERE location IN ('Bangalore', 'Mumbai')
);

 SELECT employee_name, salary, department
FROM employees
where salary >(
 select max(salary) from employees
 where department = 'HR'
 
 );
 SELECT employee_name, salary, department
FROM employees e
where salary >(
 select max(salary) from employees)
 and department in (
   select department_name from departments 
    where department = e.department
 
 
 );
 

SELECT employee_name, salary, department
FROM employees 
where salary >(
 select avg(salary) from employees
 where department = 'IT'
 )
 and department != 'IT' ;
SELECT employee_name, salary, department
FROM employees 
where salary >(
 select avg(salary) from employees
 where department = 'Finance'
 )
 and department != 'Finance' ;

SELECT employee_name, salary, department
FROM employees e
where salary > (
 select avg(salary) from employees 
 where department = e.department)
 and department in (
  select department_name from departments 
   where location in ('Hyderabad','Bangalore')
 );

--CTE stands for Common Table Expression.

--A CTE is a temporary, named result set that we create inside a SQL query and use in the main query.

--Imagine you have a complicated SQL query. Instead of writing everything together, you can divide it 
--into smaller steps, give each step a name,
--and then use those steps in your final query.

WITH company_avg AS (
    SELECT AVG(salary) AS avg_salary
    FROM employees
)

 SELECT employee_name, salary
FROM employees
WHERE salary > (
    SELECT avg_salary
    FROM company_avg
);

WITH high_salary AS (
    SELECT employee_name, salary
    FROM employees
    WHERE salary > 50000
)

SELECT *
FROM high_salary;

with high_salary as (
select employee_name, salary from employees 
where salary > 60000
)

select* from high_salary;

with avg_salary as (
 select department , avg(salary) as ave_salary from employees group by department)


 select department, 
  ave_salary from avg_salary;
 
 with highest_salary as(
  select department,max(salary) as maxmimum_salary from employees group by department) 
  
  select department, maxmimum_salary from highest_salary ;
  
  with avg_salary as (
  select department, avg(salary) as average_salary from employees
   group by department   having avg(salary) > 50000 )
  
  select department, average_salary from avg_salary ;
 
with total_salary as(
 select department , employee_name , salary from employees where salary > 50000
 
)
select department, employee_name , salary from  total_salary;
 
with paid_salary as (
 select department ,sum(salary) as total_salary from employees group by department
)

select department,total_salary from paid_salary;
with paid_salary as (
 select department ,sum(salary) as total_salary from employees group by department order by total_salary desc
)

select department,total_salary from paid_salary;

with paid_salary as(
 select department , sum(salary) as total_salary from employees group by department having sum(salary)> 100000 
)
select department, total_salary from paid_salary;

with highest_paid as (
select employee_name,department,max(salary) as maximum_salary from employees group by employee_name, department 
)
select employee_name,department, maximum_salary from highest_paid; 


with avg_salary as (
select department,avg(salary) as average_salary from employees group by  department 
)
SELECT e.employee_name, e.department, e.salary
FROM employees e
JOIN avg_salary as a
on e.department = a.department 
and e.salary > a.average_salary;

with avg_salary as (
select department,avg(salary) as average_salary from employees group by  department 
)
SELECT e.employee_name, e.department, e.salary
FROM employees e
JOIN avg_salary as a
on e.department = a.department 
and e.salary < a.average_salary;

WITH employee_salary AS (
    SELECT employee_name, department, salary
    FROM employees
)
SELECT employee_name, department, salary
FROM employee_salary
ORDER BY salary DESC
LIMIT 2;

with total_employee as(
select department,count(*) as total_employees from employees group by department
)

select department, total_employees from total_employee ;

with total_employee as(
select department,count(*) as total_employees from employees group by department having count(*) >= 2
)

select department, total_employees from total_employee ;

 WITH employee_details AS (
    SELECT
        e.employee_name,
        d.department_name,
        d.location
    FROM employees e
    JOIN departments d
        ON e.department_id = d.department_id
)
SELECT
    employee_name,
    department_name,
    location
FROM employee_details;

with employee_details as (
select e.employee_name,
         e.salary, 
       d.department_name, 
       d.location 
      
    from employees e join departments d
    on e.department_id = d.department_id
    and d.location = 'Hyderabad'

)

SELECT
    employee_name,
    department_name,
    location,
    salary
FROM employee_details;


WITH department_summary AS (
    SELECT
        d.department_name,
        d.location,
        COUNT(e.employee_id) AS total_employees,
        AVG(e.salary) AS average_salary
    FROM departments d
    INNER JOIN employees e
        ON d.department_id = e.department_id
    GROUP BY
        d.department_name,
        d.location
)
SELECT
    department_name,
    location,
    total_employees,
    average_salary
FROM department_summary;

