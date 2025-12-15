import json
from statistics import mean

with open('data.txt', 'r') as file1:
    customers = []
    for line in file1:
        fields = line.strip().split(',')
        customers.append(fields)

with open('stats.json', 'w') as file1:

    max_quantity = max(int(customer[2]) for customer in customers)
    max_qty_customers = {customer[0]: customer[2] for customer in customers if int(customer[2]) == max_quantity}


    products = [int(customer[2]) for customer in customers]
    purchases = [int(customer[2]) * float(customer[3]) for customer in customers]

    customers_total_spent = {}

    for customer in customers:
        customer_name = customer[0]
        expenses = int(customer[2]) * float(customer[3])

        if customer_name in customers_total_spent:
            customers_total_spent[customer_name] += expenses
        else:
            customers_total_spent[customer_name] = expenses

    print(customers_total_spent)

    products_totals = {}
    for customer in customers:
        product = customer[1]
        quantity = int(customer[2])

        if product in products_totals:
            products_totals[product] += quantity
        else:
            products_totals[product] = quantity


    data = {
        'max_products_purchased': max_qty_customers ,
        'max_spent_total': max(customers_total_spent, key=customers_total_spent.get),
        'mean_purchases_by_products': mean(products),
        'mean_purchases': mean(purchases),
        'best_selling': max(products_totals, key=products_totals.get)
    }

    json.dump(data, file1, indent=2)





