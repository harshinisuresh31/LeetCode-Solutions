with HighestNum as(
    select num,
           lag(num) over(order by id) as prev_num,
           lead(num) over(order by id) as next_num from Logs
)
select distinct num as ConsecutiveNums from HighestNum
where num = prev_num and num = next_num;