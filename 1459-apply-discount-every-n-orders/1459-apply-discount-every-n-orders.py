class Cashier:

    def __init__(self, n, discount, products, prices):
        self.n = n
        self.discount = discount
        self.count = 0

        self.price_map = {
            products[i]: prices[i]
            for i in range(len(products))
        }

    def getBill(self, product, amount):
        self.count += 1

        total = 0

        for i in range(len(product)):
            total += self.price_map[product[i]] * amount[i]

        if self.count % self.n == 0:
            total *= (100 - self.discount) / 100

        return float(total)