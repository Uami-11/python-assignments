TAX_RATE = 0.13


def apply_discount(price, percent):
    return price * (1 - percent / 100)


def apply_tax(price):
    return price * (1 + TAX_RATE)


def final_price(price, discount_pct):
    return apply_tax(apply_discount(price, discount_pct))
