# Aprsentação 
print("==========================================")
print (" Algoritmo que calcula o valor final da compra ")
print()
# Entrada de dados
valor = float(input("Informe qual valor da compra: "))
modo = input("Informe o modo de pagamento, se for pagamento a vista digite (vf), para pagamento no cartão a vista (vc), se quiser " \
"parcelar a compra em 3 vezes (p3), e se quiser parcelar em 4 vezes (p4):   ")
print()
# Processamento de dados e saida de dados
if modo == "vf":  
    desconto = valor / 10
    valor_final = valor - desconto

    print(f"O valor a ser pago com o desconto pelo pagamento a vista é de: R$:{valor_final: .2f}")

elif modo == "vc":
    desconto = valor / 5
    valor_final = valor - desconto

    print(f"O valor a ser pago com o desconto pelo pagamento a vista no cartão é de: R$:{valor_final: .2f}")

elif modo == "p3":
    desconto = 0
    valor_final = valor - desconto

    print(f"O valor a ser pago conforme o modo de pagamento é de: R$:{valor_final: .2f}")

elif modo == "p4":
    desconto = valor / 15
    valor_final = valor + desconto

    print(f"O valor a ser pago com o desconto pelo pagamento a vista no cartão é de: R$:{valor_final: .2f}")

print("==========================================")
