from payment_service import PaymentService
from credit_card import CreditCardPayment
from upi import UpiPayment
from net_banking import NetBankingPayment


payment = PaymentService(CreditCardPayment())

print("===== Credit Card =====")
payment.pay(500)

print()

payment.set_payment_strategy(UpiPayment())

print("===== UPI =====")
payment.pay(250)

print()

payment.set_payment_strategy(NetBankingPayment())

print("===== Net Banking =====")
payment.pay(1000)