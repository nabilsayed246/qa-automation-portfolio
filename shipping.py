def calculate_shipping(order_total,is_member):
    shipping_fee=0

    if order_total<0:
        raise ValueError ("Order total cannot be negative")
    elif order_total<100 and not is_member:
        shipping_fee=10
    

    return shipping_fee


print(type(99))
print(type(99.99))
print(type("99.99"))
print(type(False))