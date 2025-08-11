ano_2_digitos: int = 25
tempo_minutos: int = (150 + ano_2_digitos)
tempo_horas: float = 2.25

print("-----Operações--------------")
print(f"Calcule quantas horas equivalem a tempo_minutos: {tempo_minutos / 60:.2f}")
print(f"Calcule quantos minutos equivalem a tempo_horas: {tempo_horas * 60:.2f}")
print(f"tempo_minutos equivale à {tempo_minutos / 60:.2f} horas, enquanto tempo_horas equivale à {tempo_horas * 60:.2f} minutos.")
print("-------------------------------------")
