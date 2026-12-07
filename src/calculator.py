from decimal import Decimal, ROUND_HALF_UP


CENT = Decimal('0.01')


def money(value):
    return Decimal(str(value)).quantize(CENT, rounding=ROUND_HALF_UP)


def calculate_payment(amount, discount_percent=0, tax_percent=0, fee=0):
    """Return an itemized payment summary using decimal arithmetic."""
    amount = money(amount)
    fee = money(fee)
    discount_percent = Decimal(str(discount_percent))
    tax_percent = Decimal(str(tax_percent))
    if amount < 0 or fee < 0:
        raise ValueError('Amount and fee must be non-negative')
    if not 0 <= discount_percent <= 100:
        raise ValueError('Discount must be between 0 and 100 percent')
    if not 0 <= tax_percent <= 100:
        raise ValueError('Tax must be between 0 and 100 percent')
    discount = money(amount * discount_percent / 100)
    subtotal = amount - discount
    tax = money(subtotal * tax_percent / 100)
    return {
        'amount': amount,
        'discount': discount,
        'subtotal': subtotal,
        'tax': tax,
        'fee': fee,
        'total': subtotal + tax + fee,
    }
