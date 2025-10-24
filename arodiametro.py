def calcular_diametro(largura, perfil, aro):
    """
    Calcula o diâmetro total de um pneu em milímetros.
    """
    diametro = (2 * largura * (perfil / 100)) + (aro * 25.4)
    return diametro


def converter_aro(largura, perfil, aro_atual, novo_aro):
    """
    Retorna o perfil aproximado necessário para manter o mesmo diâmetro
    ao trocar o tamanho do aro.
    """
    diametro_original = calcular_diametro(largura, perfil, aro_atual)
    novo_perfil = ((diametro_original - (novo_aro * 25.4)) / (2 * largura)) * 100
    return novo_perfil


# Programa principal
print("=== Cálculo de Diâmetro de Pneu ===")
largura = float(input("Digite a largura do pneu (em mm): "))
perfil = float(input("Digite o perfil do pneu (%): "))
aro = float(input("Digite o aro atual (em polegadas): "))

diametro = calcular_diametro(largura, perfil, aro)
print(f"\nO diâmetro total do pneu é: {diametro:.2f} mm")

novo_aro = float(input("\nDigite o novo aro desejado (em polegadas): "))
novo_perfil = converter_aro(largura, perfil, aro, novo_aro)
print(f"O perfil aproximado para manter o mesmo diâmetro é: {novo_perfil:.1f}%")
