PAYMENT_METHODS = ["card", "bank_transfer"]


class UnknownPaymentMethod(Exception):
    pass


def pay(order, method):
    """Mark an order as paid. `order` is a dict with `total_cents` and `status`."""
    if method not in PAYMENT_METHODS:
        raise UnknownPaymentMethod(method)
    if order["status"] != "open":
        raise ValueError("order is not open")
    order["status"] = "paid"
    order["method"] = method
    return order
