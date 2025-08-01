def Evaluarnumeros(numero):
	if numero == 10:
		print("El numero ingresado es 10")
	elif numero == 7:
		print("Este numero es comodin")
	elif numero % 2 == 0:
		print("Este numero es par")
	else:
		print("Este numero es impar") 
def  main():
	numero = int(input("Coloca un numero: "))
	Evaluarnumeros(numero)

if __name__ == "__main__":
	main()
