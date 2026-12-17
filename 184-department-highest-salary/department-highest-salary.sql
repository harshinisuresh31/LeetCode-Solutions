select Department, Employee, Salary From
(select d.name as Department,
       e.name as Employee,
       e.salary as Salary,
       dense_rank() over(partition by d.id order by salary desc) as rnk from Employee e join Department d on e.departmentId = d.id)t
       where rnk = 1;
      