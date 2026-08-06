CREATE DATABASE StudentManagementSystem;
USE StudentManagementSystem;

CREATE TABLE Departments (
    DepartmentID INT PRIMARY KEY AUTO_INCREMENT,
    DepartmentName VARCHAR(100) NOT NULL
);
CREATE TABLE Students (
    StudentID INT PRIMARY KEY AUTO_INCREMENT,
    FirstName VARCHAR(50) NOT NULL,
    LastName VARCHAR(50) NOT NULL,
    Email VARCHAR(100) UNIQUE,
    DateOfBirth DATE
);
CREATE TABLE Lecturers (
    LecturerID INT PRIMARY KEY AUTO_INCREMENT,
    FirstName VARCHAR(50),
    LastName VARCHAR(50),
    DepartmentID INT,
    FOREIGN KEY (DepartmentID)
        REFERENCES Departments(DepartmentID)
);
CREATE TABLE Courses (
    CourseID INT PRIMARY KEY AUTO_INCREMENT,
    CourseName VARCHAR(100),
    Credits INT,
    DepartmentID INT,
    LecturerID INT,
    FOREIGN KEY (DepartmentID)
        REFERENCES Departments(DepartmentID),
    FOREIGN KEY (LecturerID)
        REFERENCES Lecturers(LecturerID)
);
CREATE TABLE Enrollments (
    EnrollmentID INT PRIMARY KEY AUTO_INCREMENT,
    StudentID INT,
    CourseID INT,
    Semester VARCHAR(20),

    FOREIGN KEY (StudentID)
        REFERENCES Students(StudentID),

    FOREIGN KEY (CourseID)
        REFERENCES Courses(CourseID)
);
CREATE TABLE Marks (
    MarkID INT PRIMARY KEY AUTO_INCREMENT,
    EnrollmentID INT,
    TestMark DECIMAL(5,2),
    ExamMark DECIMAL(5,2),
    FinalMark DECIMAL(5,2),

    FOREIGN KEY (EnrollmentID)
        REFERENCES Enrollments(EnrollmentID)
);