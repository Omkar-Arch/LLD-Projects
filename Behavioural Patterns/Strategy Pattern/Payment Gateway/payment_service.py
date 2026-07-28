from payment_strategy import PaymentStrategy

class PaymentService:
    def __init__(self, payment_strategy: PaymentStrategy):
        self.__payment_strategy = payment_strategy

    def set_payment_strategy(self, new_strategy: PaymentStrategy):
        self.__payment_strategy = new_strategy

    def pay(self, amount: float):        
        self.__payment_strategy.pay(amount)