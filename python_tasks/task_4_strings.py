# Task: String Formatting
# Goal: Transform a raw SKU into a readable title.

def format_sku(sku_string):
    """
    Instructions: Convert 'engine-oil-10w30' to 'Engine Oil 10w30'.
    """
    return " ".join(part for part in sku_string.split('-') if not part.isdigit())
    

# Test: format_sku("brake-pads-ceramic") -> "Brake Pads Ceramic"
print(format_sku("engine-oil-10w30"))
