def dollar_to_euro(dollar_value):
	return dollar_value * 0.91

def euro_to_yen(euro_value):
	return euro_value * 161.70

####### ↓ YOUR CODE BELOW ↓ #######
nuevacantidad = dollar_to_euro(137)
nuevoyen = euro_to_yen(nuevacantidad)
print(nuevoyen)