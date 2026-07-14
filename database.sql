-- Team Task Tracker: database schema
-- Author: Krishangee Handique

CREATE DATABASE IF NOT EXISTS task_tracker;
USE task_tracker;

CREATE TABLE IF NOT EXISTS users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(50) NOT NULL UNIQUE,
    password VARCHAR(100) NOT NULL,
    role ENUM('admin', 'manager') NOT NULL DEFAULT 'manager'
);

CREATE TABLE IF NOT EXISTS employees (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    department VARCHAR(100)
);

CREATE TABLE IF NOT EXISTS tasks (
    id INT AUTO_INCREMENT PRIMARY KEY,
    title VARCHAR(255) NOT NULL,
    employee_id INT NOT NULL,
    status ENUM('Pending', 'Completed') NOT NULL DEFAULT 'Pending',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (employee_id) REFERENCES employees(id) ON DELETE CASCADE
);

-- Sample seed data for local testing
INSERT INTO users (username, password, role) VALUES
    ('admin', 'admin123', 'admin'),
    ('manager', 'manager123', 'manager');

INSERT INTO employees (name, department) VALUES
    ('Aditi Sharma', 'Engineering'),
    ('Rohan Verma', 'Design'),
    ('Priya Nair', 'QA');
