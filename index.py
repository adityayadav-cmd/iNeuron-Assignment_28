# 1. Create a table (student) with 3 columns (rollno, name, course).
'''CREATE TABLE student (
    rollno INT,
    name VARCHAR(50),
    course VARCHAR(50)
);'''

# 2. Insert records for 4 students.
'''INSERT INTO student VALUES (1, 'Amit', 'Python');
INSERT INTO student VALUES (2, 'Rohit', 'Java');
INSERT INTO student VALUES (3, 'Suman', 'Python');
INSERT INTO student VALUES (4, 'Neha', 'C++');'''

# 3. Write a Select query to fetch all the students.
'''SELECT * FROM student;'''

# 4. Update the student name of rollno 3 with ‘Mohan’
'''UPDATE student
SET name = 'Mohan'
WHERE rollno = 3;'''

# 5. Delete any student from table with their rollno.
'''DELETE FROM student
WHERE rollno = 4;'''

# 6. Delete all the data from student table.
'''DELETE FROM student;'''

# 7. Drop the student table.
'''DROP TABLE student;'''

# 8. Create Courses table (cid, cname) where cid is a primary key and Student table (rollno, name, cid) where rollno is a primary key and cid is a foreign key.
'''CREATE TABLE Courses (
    cid INT PRIMARY KEY,
    cname VARCHAR(50)
);'''

'''CREATE TABLE Student (
    rollno INT PRIMARY KEY,
    name VARCHAR(50),
    cid INT,
    FOREIGN KEY (cid) REFERENCES Courses(cid)
);'''

# 9. Insert data in both the tables.
'''INSERT INTO Courses VALUES (1, 'Python');
INSERT INTO Courses VALUES (2, 'Java');

INSERT INTO Student VALUES (101, 'Amit', 1);
INSERT INTO Student VALUES (102, 'Rohit', 2);
INSERT INTO Student VALUES (103, 'Neha', 1);'''

# 10. Select all the students who are doing a specific course, eg. Python.
'''SELECT Student.rollno, Student.name
FROM Student
JOIN Courses
ON Student.cid = Courses.cid
WHERE Courses.cname = 'Python';'''

# COMPLETE ASSIGNMENT 28
