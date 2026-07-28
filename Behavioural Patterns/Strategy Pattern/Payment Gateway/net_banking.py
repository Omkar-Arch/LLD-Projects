from payment_strategy import PaymentStrategy

class NetBankingPayment(PaymentStrategy):
    def pay(self, amount: float):
        print(f"Paying {amount} using Net Banking payment method.")