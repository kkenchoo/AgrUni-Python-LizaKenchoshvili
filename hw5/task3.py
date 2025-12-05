from functools import reduce

products = [
    ('Keyboard', 49.99, 3),
    ('Mouse', 19.99, 0),
    ('Monitor', 159.99, 2),
    ('USB Cable', 4.99, 10),
    ('Headphones', 89.99, 1)
]

#1
available_products = list(filter(lambda x: x[2] > 0, products))
print(available_products)

#2
total_price_per_product = list(map(lambda x: round(x[1] * x[2], 2), available_products))
print(total_price_per_product)

#3
total_price = reduce(lambda x, y: x + y, total_price_per_product)
print(total_price)