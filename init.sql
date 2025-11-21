CREATE TABLE IF NOT EXISTS students (
    id SERIAL PRIMARY KEY,
    name VARCHAR(50) NOT NULL,
    department VARCHAR(50),
    role VARCHAR(50)
);

INSERT INTO students (name, department, role) VALUES ('Nazim', 'Information_Technology', 'Student_Head');
INSERT INTO students (name, department, role) VALUES ('AbhisheK', 'Computer_Science', 'Student_Asstant');
INSERT INTO students (name, department, role) VALUES ('Leena', 'Intern', 'Student');
INSERT INTO students (name, department, role) VALUES ('Rohan', 'Senior_Intern', 'Student');

