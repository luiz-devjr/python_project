import time

saldo = 0
limite = 500
extrato = ""
numero_de_saque = 0
LIMITE_SAQUE = 3

menu = """
[1]- Depositar
[2]- Sacar
[3]- Extrato
[4]- Sair 
"""

while True:
      print(menu)
      opcao = int(input("informe o numero da operacao: "))
      
      match opcao:
            case 1:
                  deposito = float(input("informe o valor a ser depositado: "))
                  if deposito < 0:
                        print("informe um valor positivo!")
                  else:
                        saldo += deposito
                        extrato += f"Deposito: R${deposito:.2f}\n"
                  
            case 2:
                  if LIMITE_SAQUE > 0:
                        saque = float(input("informe o valor do saque: "))
                        if saldo > 0 and saldo >= saque and saque <= limite:
                              saldo -= saque
                              extrato += f"Saque: R${saque:.2f}\n"
                              LIMITE_SAQUE -= 1
                        else:
                              if saque > limite:
                                    print("Passou o limite para saque!\n\n")
                              else:
                                    print("saldo insuficiente!\n\n")        
                  else:
                        print("limite de saque atingido!")
                        time.sleep(3)
                  
                  
            case 3:
                  print("***********EXTRATO***********\n")
                  print("Nao foram realizadas movimentacoes."if not extrato else extrato)
                  print(f"saldo disponivel: R$ {saldo:.2f}\n")
                  time.sleep(4)

            case 4:
                  break             
            case _:
                  print("operação inválida!")
                  
                  