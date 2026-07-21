def validate_inputs(symbol: str, side: str, order_type: str, quantity: float, price: float = None):
    symbol = symbol.upper()
    side = side.upper()
    order_type = order_type.upper()
    
    if side not in ['BUY', 'SELL']:
        raise ValueError(f"Invalid side: '{side}'. Must be 'BUY' or 'SELL'.")
        
    if order_type not in ['MARKET', 'LIMIT']:
        raise ValueError(f"Invalid order type: '{order_type}'. Must be 'MARKET' or 'LIMIT'.")
        
    if quantity <= 0:
        raise ValueError(f"Invalid quantity: {quantity}. Must be a positive float (> 0).")
        
    if order_type == 'LIMIT':
        if price is None:
            raise ValueError("Price is REQUIRED for LIMIT orders.")
        if price <= 0:
            raise ValueError(f"Invalid price: {price}. Must be a positive float (> 0).")
            
    return symbol, side, order_type, quantity, price
