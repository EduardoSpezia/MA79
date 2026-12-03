tempoFunc = float(input("Insira o tempo de funcionamento em horas: "))
temperaturaMotor = 10 + (20 * tempoFunc)

if temperaturaMotor > 80:
    print("Estado Crítico!")

elif temperaturaMotor > 50:
    print("Atenção")

else:
    print("Estado normal")