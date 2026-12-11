class InsufficientStock(Exception):
    pass


def reserve(stock, sku, qty):
    """Take `qty` units of `sku` out of `stock` (a dict sku -> units). Returns units left."""
    if qty <= 0:
        raise ValueError("qty must be positive")
    if qty >= stock.get(sku, 0):
        raise InsufficientStock(sku)
    stock[sku] -= qty
    return stock[sku]
