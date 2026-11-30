185. Department Top Three Salaries
Hard
Topics
premium lock icon
Companies
SQL Schema
Pandas Schema
Table: Employee

+--------------+---------+
| Column Name  | Type    |
+--------------+---------+
| id           | int     |
| name         | varchar |
| salary       | int     |
| departmentId | int     |
+--------------+---------+
id is the primary key (column with unique values) for this table.
departmentId is a foreign key (reference column) of the ID from the Department table.
Each row of this table indicates the ID, name, and salary of an employee. It also contains the ID of their department.
 

Table: Department

+-------------+---------+
| Column Name | Type    |
+-------------+---------+
| id          | int     |
| name        | varchar |
+-------------+---------+
id is the primary key (column with unique values) for this table.
Each row of this table indicates the ID of a department and its name.
 

A company's executives are interested in seeing who earns the most money in each of the company's departments. A high earner in a department is an employee who has a salary in the top three unique salaries for that department.

Write a solution to find the employees who are high earners in each of the departments.

Return the result table in any order.

The result format is in the following example.

 

Example 1:

Input: 
Employee table:
+----+-------+--------+--------------+
| id | name  | salary | departmentId |
+----+-------+--------+--------------+
| 1  | Joe   | 85000  | 1            |
| 2  | Henry | 80000  | 2            |
| 3  | Sam   | 60000  | 2            |
| 4  | Max   | 90000  | 1            |
| 5  | Janet | 69000  | 1            |
| 6  | Randy | 85000  | 1            |
| 7  | Will  | 70000  | 1            |
+----+-------+--------+--------------+
Department table:
+----+-------+
| id | name  |
+----+-------+
| 1  | IT    |
| 2  | Sales |
+----+-------+
Output: 
+------------+----------+--------+
| Department | Employee | Salary |
+------------+----------+--------+
| IT         | Max      | 90000  |
| IT         | Joe      | 85000  |
| IT         | Randy    | 85000  |
| IT         | Will     | 70000  |
| Sales      | Henry    | 80000  |
| Sales      | Sam      | 60000  |
+------------+----------+--------+
Explanation: 
In the IT department:
- Max earns the highest unique salary
- Both Randy and Joe earn the second-highest unique salary
- Will earns the third-highest unique salary

In the Sales department:
- Henry earns the highest salary
- Sam earns the second-highest salary
- There is no third-highest salary as there are only two employees
 

Constraints:

There are no employees with the exact same name, salary and department.

























SELECT
    d.name AS Department,
    e.name AS Employee,
    e.salary AS Salary
FROM (
    SELECT
        name,
        salary,
        departmentId,
        DENSE_RANK() OVER (
            PARTITION BY departmentId
            ORDER BY salary DESC
        ) AS rnk
    FROM Employee
) e
JOIN Department d
    ON e.departmentId = d.id
WHERE e.rnk <= 3;

























# Write your MySQL query statement below
with rankedsalaries as(
select d.name as Department,
e.name as Employee,
e.salary as Salary,
dense_rank() over(partition by e.departmentId order by e.salary desc)
as rnk from Employee e
inner join department d
on e.departmentId = d.id)
select Department, Employee, Salary from rankedsalaries
where rnk <=3;






















# Write your MySQL query statement below
with temp as (
    select e.name as Employee,e.salary as Salary,d.name as Department,
        dense_rank() over(partition by d.name order by e.salary desc) as rnk
    from employee e 
    inner join department d on e.departmentid = d.id
)
select Department, Employee, Salary
from temp 
where rnk <= 3 
order by Salary desc





















with cte as (
    select d.name as department, e.name, e.salary, dense_rank() over(partition by d.id order by e.salary desc) as sal_rank
    from Employee e join Department d on e.departmentId = d.id
) 
select cte.department as 'Department', cte.name as 'Employee', cte.salary as 'Salary'
from cte
where sal_rank <= 3 
























# Write your MySQL query statement below
with cte as (
select Department.name as Department
, Employee.name as Employee
, salary as Salary
, dense_rank() over (partition by Department.name order by salary desc) as salary_rank
from Employee
join Department
on Employee.departmentId = Department.id)
select Department, Employee, Salary
from cte 
where salary_rank <= 3
