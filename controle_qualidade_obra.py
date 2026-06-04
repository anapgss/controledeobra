# ============================================================
#  CONTROLE DE QUALIDADE DE OBRA
#  Autor: Ana Paula Gomes Soares
#  Descrição: Script para registrar e analisar não conformidades
#             em obras de engenharia civil
# ============================================================

import csv
import os
from datetime import datetime

ARQUIVO = "registros_nc.csv"
COLUNAS = ["id", "data", "local", "descricao", "responsavel", "status", "prioridade"]

# ── Inicializa o arquivo CSV se não existir ───────
def inicializar_arquivo():
    if not os.path.exists(ARQUIVO):
        with open(ARQUIVO, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=COLUNAS)
            writer.writeheader()
        print(f"✅ Arquivo '{ARQUIVO}' criado com sucesso.\n")

# ── Gera ID automático ──────────────
def proximo_id():
    registros = listar_registros()
    if not registros:
        return 1
    return max(int(r["id"]) for r in registros) + 1

# ── Registrar nova não conformidade ──────────────
def registrar_nc():
    print("\n📋 REGISTRAR NÃO CONFORMIDADE")
    print("-" * 35)
    local       = input("Local da obra (ex: Bloco A, Fundação): ").strip()
    descricao   = input("Descrição do problema: ").strip()
    responsavel = input("Responsável pela correção: ").strip()
    prioridade  = input("Prioridade (Alta / Média / Baixa): ").strip().capitalize()

    if prioridade not in ["Alta", "Média", "Baixa"]:
        print("⚠️  Prioridade inválida. Usando 'Média' como padrão.")
        prioridade = "Média"

    registro = {
        "id":          proximo_id(),
        "data":        datetime.now().strftime("%d/%m/%Y %H:%M"),
        "local":       local,
        "descricao":   descricao,
        "responsavel": responsavel,
        "status":      "Aberta",
        "prioridade":  prioridade,
    }

    with open(ARQUIVO, "a", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=COLUNAS)
        writer.writerow(registro)

    print(f"\n✅ NC #{registro['id']} registrada com sucesso!")

# ── Listar todos os registros ──────────────
def listar_registros():
    if not os.path.exists(ARQUIVO):
        return []
    with open(ARQUIVO, "r", encoding="utf-8") as f:
        return list(csv.DictReader(f))

# ── Exibir registros em tabela simples ────────────
def exibir_registros(registros=None):
    if registros is None:
        registros = listar_registros()

    if not registros:
        print("\n📭 Nenhuma não conformidade registrada ainda.")
        return

    print("\n" + "=" * 75)
    print(f"{'ID':<5} {'Data':<17} {'Local':<15} {'Prioridade':<10} {'Status':<12} {'Responsável'}")
    print("=" * 75)
    for r in registros:
        print(f"{r['id']:<5} {r['data']:<17} {r['local']:<15} {r['prioridade']:<10} {r['status']:<12} {r['responsavel']}")
    print("=" * 75)
    print(f"Total: {len(registros)} registro(s)\n")

# ── Atualizar status de uma NC ────────────────────
def atualizar_status():
    exibir_registros()
    registros = listar_registros()
    if not registros:
        return

    try:
        nc_id = int(input("Digite o ID da NC para atualizar: "))
    except ValueError:
        print("❌ ID inválido.")
        return

    novo_status = input("Novo status (Aberta / Em andamento / Resolvida): ").strip().capitalize()
    if novo_status not in ["Aberta", "Em andamento", "Resolvida"]:
        print("❌ Status inválido.")
        return

    atualizado = False
    for r in registros:
        if int(r["id"]) == nc_id:
            r["status"] = novo_status
            atualizado = True
            break

    if not atualizado:
        print(f"❌ NC #{nc_id} não encontrada.")
        return

    with open(ARQUIVO, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=COLUNAS)
        writer.writeheader()
        writer.writerows(registros)

    print(f"✅ Status da NC #{nc_id} atualizado para '{novo_status}'!")

# ── Relatório resumido ───────────────────────────────────────
def relatorio():
    registros = listar_registros()
    if not registros:
        print("\n📭 Nenhum dado para gerar relatório.")
        return

    total     = len(registros)
    abertas   = sum(1 for r in registros if r["status"] == "Aberta")
    andamento = sum(1 for r in registros if r["status"] == "Em andamento")
    resolvidas= sum(1 for r in registros if r["status"] == "Resolvida")
    altas     = sum(1 for r in registros if r["prioridade"] == "Alta")

    print("\n📊 RELATÓRIO DE CONTROLE DE QUALIDADE")
    print("-" * 40)
    print(f"  Total de NCs registradas : {total}")
    print(f"  🔴 Abertas               : {abertas}")
    print(f"  🟡 Em andamento          : {andamento}")
    print(f"  🟢 Resolvidas            : {resolvidas}")
    print(f"  ⚠️  Alta prioridade       : {altas}")
    if total > 0:
        taxa = round((resolvidas / total) * 100, 1)
        print(f"  ✅ Taxa de resolução     : {taxa}%")
    print("-" * 40)

# ── Filtrar por status ───────────────────────────────────────
def filtrar_por_status():
    status = input("Filtrar por status (Aberta / Em andamento / Resolvida): ").strip().capitalize()
    registros = [r for r in listar_registros() if r["status"] == status]
    if not registros:
        print(f"\n📭 Nenhuma NC com status '{status}'.")
    else:
        exibir_registros(registros)

# ── Menu principal ───────────────────────────────────────────
def menu():
    inicializar_arquivo()
    while True:
        print("\n🏗️  SISTEMA DE CONTROLE DE QUALIDADE DE OBRA")
        print("=" * 45)
        print("  1. Registrar não conformidade")
        print("  2. Listar todas as NCs")
        print("  3. Atualizar status de uma NC")
        print("  4. Filtrar por status")
        print("  5. Gerar relatório")
        print("  0. Sair")
        print("=" * 45)

        opcao = input("Escolha uma opção: ").strip()

        if opcao == "1":
            registrar_nc()
        elif opcao == "2":
            exibir_registros()
        elif opcao == "3":
            atualizar_status()
        elif opcao == "4":
            filtrar_por_status()
        elif opcao == "5":
            relatorio()
        elif opcao == "0":
            print("\n👋 Encerrando sistema. Até logo!")
            break
        else:
            print("❌ Opção inválida. Tente novamente.")

if __name__ == "__main__":
    menu()