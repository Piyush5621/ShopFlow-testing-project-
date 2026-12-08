class ShopFlowError(Exception):
    pass


class ValidationError(ShopFlowError):
    pass


class InsufficientStockError(ShopFlowError):
    pass
