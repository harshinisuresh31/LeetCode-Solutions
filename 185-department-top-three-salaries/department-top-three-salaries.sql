with HigestSalary as (
    select
    d.name as Department,
    e.name as Employee,
    e.salary as Salary,
    dense_rank()over(partition by e.departmentId order by salary desc) as rng from Employee e join Department d on e.departmentId = d.id)
select Department,Employee,Salary from HigestSalary
where rng <= 3;