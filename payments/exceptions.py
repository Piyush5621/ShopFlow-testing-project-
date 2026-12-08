from common.exceptions import ShopFlowError


class InsufficientBalanceError(ShopFlowError):
    pass


class InvalidPaymentError(ShopFlowError):
    pass
