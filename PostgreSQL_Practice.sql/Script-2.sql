create table STUDENTS_PERSONAL(

student_id	    INT primary key ,
student_name	VARCHAR(100),
father_name  	VARCHAR(100),
email	        VARCHAR(150),
phone_number	BIGINT,
age	            smallint,
gender      	CHAR(1),
date_of_birth	DATE,
address	        TEXT,
city	        VARCHAR(50),
pincode	        INTEGER,
blood_group  	VARCHAR(5)

);

create table STUDENTS_ACADEMIC(
academic_id 	      INT primary key ,
student_id	          INT,
course_name	          VARCHAR(100),
course_fees        	  NUMERIC(10,2),
attendance_percentage DECIMAL(5,2),
is_active          	  BOOLEAN,
admission_date	      DATE,
admission_time	      TIME,
admission_timestamp	  TIMESTAMP,
semester	          smallint,
cgpa	              real,
scholarship_amount	  DOUBLE PRECISION,
course_duration	      interval,
student_roll_number	  BIGINT
);

alter table STUDENTS_ACADEMIC add constraint
fk_students foreign key (student_id) references 
students_personal (student_id);
insert into STUDENTS_PERSONAL(student_id,student_name,father_name,email,phone_number,age,gender,date_of_birth,address,city,pincode,blood_group)
values(101, 'Rahul Sharma', 'Amit Sharma', 'rahul@gmail.com', 9876543210, 21, 'M', '2005-04-12', 'MG Road', 'Hyderabad', 500001, 'B+'),

(102, 'Priya Verma', 'Rajesh Verma', 'priya@gmail.com', 9876543211, 22, 'F', '2004-06-15', 'Anna Nagar', 'Chennai', 600040, 'O+'),

(103, 'Amit Kumar', 'Suresh Kumar', 'amit@gmail.com', 9876543212, 20, 'M', '2006-02-20', 'Sector 15', 'Delhi', 110001, 'A+'),

(104, 'Sneha Reddy', 'Ramesh Reddy', 'sneha@gmail.com', 9876543213, 23, 'F', '2003-08-10', 'Banjara Hills', 'Hyderabad', 500034, 'AB+'),

(105, 'Arjun Patel', 'Mahesh Patel', 'arjun@gmail.com', 9876543214, 21, 'M', '2005-11-25', 'Navrangpura', 'Ahmedabad', 380009, 'O-'),

(106, 'Neha Singh', 'Vikram Singh', 'neha@gmail.com', 9876543215, 22, 'F', '2004-03-18', 'Gomti Nagar', 'Lucknow', 226010, 'B-'),

(107, 'Karan Mehta', 'Sanjay Mehta', 'karan@gmail.com', 9876543216, 24, 'M', '2002-07-05', 'Andheri', 'Mumbai', 400053, 'A-'),

(108, 'Pooja Nair', 'Mohan Nair', 'pooja@gmail.com', 9876543217, 20, 'F', '2006-09-14', 'Kakkanad', 'Kochi', 682030, 'O+'),

(109, 'Vikash Yadav', 'Rakesh Yadav', 'vikash@gmail.com', 9876543218, 23, 'M', '2003-01-30', 'Salt Lake', 'Kolkata', 700064, 'AB-'),

(110, 'Anjali Gupta', 'Deepak Gupta', 'anjali@gmail.com', 9876543219, 21, 'F', '2005-12-08', 'Civil Lines', 'Jaipur', 302006, 'A+');
select * from students_personal
insert into  STUDENTS_ACADEMIC( academic_id, student_id, course_name, course_fees, attendance_percentage, is_active, admission_date, admission_time, admission_timestamp, semester, cgpa, scholarship_amount, course_duration, student_roll_number)
values (1, 101, 'Python', 25000.00, 85.50, TRUE, '2026-01-10', '09:00:00', CURRENT_TIMESTAMP, 3, 8.5, 5000.00, INTERVAL '6 months', 1001),

(2, 102, 'Data Science', 45000.00, 90.25, TRUE, '2026-01-12', '09:30:00', CURRENT_TIMESTAMP, 4, 9.1, 10000.00, INTERVAL '12 months', 1002),

(3, 103, 'PostgreSQL', 15000.00, 75.50, TRUE, '2026-02-01', '10:00:00', CURRENT_TIMESTAMP, 2, 7.8, 2000.00, INTERVAL '6 months', 1003),

(4, 104, 'Python', 25000.00, 92.00, TRUE, '2026-02-05', '10:30:00', CURRENT_TIMESTAMP, 5, 9.3, 7500.00, INTERVAL '6 months', 1004),

(5, 105, 'Machine Learning', 55000.00, 80.75, TRUE, '2026-02-10', '11:00:00', CURRENT_TIMESTAMP, 4, 8.2, 8000.00, INTERVAL '12 months', 1005),

(6, 106, 'Data Science', 45000.00, 88.50, TRUE, '2026-03-01', '09:15:00', CURRENT_TIMESTAMP, 3, 8.9, 6000.00, INTERVAL '12 months', 1006),

(7, 107, 'Python', 25000.00, 70.00, FALSE, '2026-03-05', '09:45:00', CURRENT_TIMESTAMP, 6, 7.5, 0.00, INTERVAL '6 months', 1007),

(8, 108, 'PostgreSQL', 15000.00, 95.00, TRUE, '2026-03-10', '10:15:00', CURRENT_TIMESTAMP, 2, 9.5, 9000.00, INTERVAL '6 months', 1008),

(9, 109, 'Machine Learning', 55000.00, 82.50, TRUE, '2026-04-01', '10:45:00', CURRENT_TIMESTAMP, 5, 8.4, 4000.00, INTERVAL '12 months', 1009),

(10, 110, 'Data Science', 45000.00, 91.75, TRUE, '2026-04-05', '11:00:00', CURRENT_TIMESTAMP, 4, 9.2, 10000.00, INTERVAL '12 months', 1010);
select * from  STUDENTS_ACADEMIC
select student_name,city,age from students_personal
where city = 'Hyderabad';
select student_name,age , city from students_personal 
where age > 21 ;
select student_name , age ,city from students_personal 
order by age  ASC;
select student_name , age ,city from students_personal 
order by age desc;
select student_name,age,city from students_personal 
where age > 21 order by age desc;
update students_personal 
set city = 'Bangalore'
where student_name = 'rahul sharma';
update students_personal 
set age = 24 , city = 'mumbai'
where student_name = 'sneha reddy';
delete from students_personal where student_name = 'karan mehta';
alter table students_personal add column alternate_email varchar(150);
alter table students_personal rename column dob to "DOB";
alter table students_personal  drop column alternate_email;
alter table students_academic rename to student_academic;
drop table student_academic;