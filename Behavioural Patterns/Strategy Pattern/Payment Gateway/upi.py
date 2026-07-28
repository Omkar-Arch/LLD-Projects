from payment_strategy import PaymentStrategy

class UpiPayment(PaymentStrategy):
    def pay(self, amount: float):
        print(f"Paying {amount} using UPI payment method.")