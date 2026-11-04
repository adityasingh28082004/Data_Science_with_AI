CREATE TABLE students (
    id INT,
    name VARCHAR(50),
    age INT,
    city VARCHAR(50)
);

CREATE TABLE courses (
    course_id INT,
    course_name VARCHAR(100),
    course_fees INT
);

CREATE TABLE teachers (
    teacher_id INT,
    teacher_name VARCHAR(50),
    subject VARCHAR(50)
);

CREATE TABLE enrollments (
    enrollment_id INT,
    student_id INT,
    course_id INT,
    enrollment_date DATE
);

select  *from students
select *from enrollments
insert into students(id, name,age,city) values (1, 'Rahul', 21, 'Hyderabad'),
(2, 'Priya', 22, 'Bangalore'),
(3, 'Amit', 20, 'Delhi'),
(4, 'Sneha', 23, 'Mumbai'),
(5, 'Karan', 21, 'Chennai'),
(6, 'Neha', 22, 'Hyderabad'),
(7, 'Arjun', 24, 'Pune'),
(8, 'Pooja', 20, 'Delhi'),
(9, 'Vikram', 23, 'Mumbai'),
(10, 'Anjali', 21, 'Bangalore');
alter table enrollments
add column enrollment_time timestamptz;
alter table teachers rename column subject to subjects ;
select * from teachers
alter table teachers alter column teacher_id type bigint;
alter table courses add constraint unique_course_id unique (course_id);
select * from courses
insert into  courses (course_id,course_name,course_fees) 
values 
(193,'python',56464),
(3901, 'sql', 6574),
(404,'data',7488448);
alter table teachers drop column subjects;
select * from teachers;
alter table enrollments rename to enrollment;
alter table courses add constraint check_course_fees check (course_fees >= 0);
alter table students alter column age set not null ;
update students set age = 26, city = 'hyderabad'  where id = 1;
delete from students where name = 'Priya';
select * from students 
select age, name , city  from students  order by name asc;