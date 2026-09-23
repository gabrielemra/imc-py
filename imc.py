peso = float(input("Digite o seu peso em kg (ex: 55.5): "))
altura = float(input("Digite a sua altura em metros (ex: 1.60): "))
imc = peso / (altura ** 2)
print(f"Seu IMC é: {imc: .2f}")
if imc < 18.5:
  print("Classificação: Abaixo do peso")
elif imc < 25.0:
  print("Classificação: Peso normal")
elif imc < 30.0:
  print("Classificação: Sobrepeso")
elif imc < 35.0:
  print("Classificação: Obesidade Grau I")
elif imc < 40.0:
  print("Classificação: Obesidade Grau II")
else:
  print("Classificação: Obesidade Grau III")
