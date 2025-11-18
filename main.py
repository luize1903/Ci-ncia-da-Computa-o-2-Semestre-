from stagaes import model_lead
import repo
import random
import statistics

def perguntar_sn(txt): # pergunta sim/não
    while True:
        r = input(txt).strip().lower()
        if r in ["sim", "s"]:
            return "sim"
        if r in ["nao", "não", "n"]:
            return "não"
        print("Responda com sim ou não.")

def add_leads():# adiciona um lead
    tecnologia = perguntar_sn("Interesse em tecnologia? ")
    automacao = perguntar_sn("Prática em automação? ")
    desenvolvimento = perguntar_sn("Facilidade no desenvolvimento? ")
    criatividade = perguntar_sn("Alta criatividade? ")

    respostas = [tecnologia, automacao, desenvolvimento, criatividade]
    pontos = respostas.count("sim")

    if pontos >= 3:
        categoria = "Inteligência Artificial"
    elif pontos >= 1:
        categoria = "Design Digital"
    else:
        categoria = "Humanas / Outras áreas"

    lead = model_lead(
        tecnologia,
        automacao,
        desenvolvimento,
        criatividade,
        categoria
    ).to_dict()

    repo.create_lead(lead)
    print("Lead adicionado:", categoria)

def list_leads():# lista os leads salvos
    leads = repo.read_leads()
    if not leads:
        print("Nenhum lead cadastrado.")
        return
    for l in leads:
        print(l)

def gerar_dados(n=30): # dados aleatórios para consumo
    return [round(random.uniform(8, 22), 2) for _ in range(n)]

def analisar_consumo():# análise simples de energia
    dados = gerar_dados()
    media = statistics.mean(dados)
    print(f"Média: {media:.2f} kWh")
    print(f"Maior: {max(dados):.2f} kWh")
    print(f"Menor: {min(dados):.2f} kWh")
    economia = media * 0.35
    print(f"Economia com solar: {economia:.2f} kWh")
    print(f"Economia em R$: {economia * 0.8:.2f}")

def gerar_recomendacoes():# recomendações simples
    recs = [
        "Usar sensores para desligar equipamentos.",
        "Automatizar iluminação.",
        "Monitorar consumo com alertas.",
        "Reduzir uso do ar-condicionado.",
        "Adicionar painéis solares."
    ]
    for r in recs:
        print("- " + r)
# menu
def menu():
    print("\nGLOBAL SOLUTION - ENERGIAS SUSTENTÁVEIS")
    print("[1] Adicionar Lead")
    print("[2] Listar Leads")
    print("[3] Análise de Consumo")
    print("[4] Recomendações")
    print("[0] Sair")
# fluxo do programa
def main():
    while True:
        menu()
        op = input("Escolha: ").strip()
        if op == "1": add_leads()
        elif op == "2": list_leads()
        elif op == "3": analisar_consumo()
        elif op == "4": gerar_recomendacoes()
        elif op == "0": break
        else: print("Opção inválida.")

if __name__ == "__main__":
    main()
