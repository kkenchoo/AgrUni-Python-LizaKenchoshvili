from statistics import mean

employees = [
    {'name': 'Alice', 'tasks': [5,7,9], 'department':'IT'},
    {'name': 'Bob', 'tasks': [2,3,4], 'department':'Sales'},
    {'name': 'Charlie', 'tasks': [8,7,6], 'department':'IT'},
    {'name': 'Diana', 'tasks': [9,8,10], 'department':'Marketing'},
    {'name': 'George', 'tasks': [2,7,6], 'department':'IT'}
]

#1
employees_by_avg_tasks = list(map(lambda emp:{
    'name': emp['name'],
    'department': emp['department'],
    'average_tasks': mean(emp['tasks'])
}, employees))

print(employees_by_avg_tasks)

#2
avg_tasks_desc = sorted(employees_by_avg_tasks, key = lambda emp: -(emp['average_tasks']))
print(avg_tasks_desc)

#3
max_avg_tasks = max(employees_by_avg_tasks, key = lambda emp: emp['average_tasks'])
print(max_avg_tasks)

#4
result = list(filter(lambda emp: emp['average_tasks'] > 6 and emp['department'] == 'IT', employees_by_avg_tasks))
print(result)