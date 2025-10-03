def discounted(price, discount, max_discount = 20):
    price = abs(price)
    discount = abs(discount)
    max_discount = abs(max_discount)
    if max_discount >= 100:
        raise ValueError('Максимальная скидка не дожна быть больше 100')
    if discount >= max_discount:
        price_with_discount = price
    else:
        price_with_discount = price - (price * discount / 100)
    return price_with_discount

price = int(input('Введите цену: '))
# discount = int(input('Введите скидку: '))
# product = {'name': 'Samsung Galaxy S21', 'price': 65000, 'discount': 5}
# product['with_discount'] = discounted(product['price'], product['discount'])
print(discounted(100, 50))
print(discounted(100, 50, max_discount = 60))
#  discounted(product['price'], product['discount'])