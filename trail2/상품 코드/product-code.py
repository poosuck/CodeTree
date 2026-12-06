
class Product:
    def __init__(self, name='codetree', code=50):
        self.name = name
        self.code = code


product_name, product_code = input().split()
product_code = int(product_code)

# Please write your code here.
product1 = Product()
print(f'product {product1.code} is {product1.name}')

product2 = Product(product_name, product_code)
print(f'product {product2.code} is {product2.name}')