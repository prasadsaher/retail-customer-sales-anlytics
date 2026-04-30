CREATE TABLE Customers (
    customer_id INT PRIMARY KEY,
    name VARCHAR(100),
    email VARCHAR(100),
    city VARCHAR(50),
    last_updated DATETIME
);

INSERT INTO Customers VALUES
(1, 'Prasad', 'prasad@gmail.com', 'Pune', GETDATE()),
(2, 'Rahul', 'rahul@gmail.com', 'Mumbai', GETDATE());