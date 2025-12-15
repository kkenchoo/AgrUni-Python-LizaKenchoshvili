with open('data.txt', 'r') as main_file:
    customers = []
    for line in main_file:
        fields = line.strip().split(',')
        customers.append(fields)

with open('small.txt', 'w') as file1, open('high.txt', 'w') as file2:
    for customer in customers:
        total_purchase = int(customer[2]) * float(customer[3])
        if total_purchase < 10:
            file1.write(','.join(customer) + '\n')
        else:
            file2.write(','.join(customer) + '\n')





