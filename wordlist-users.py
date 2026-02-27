import argparse
import itertools
import os
import unicodedata
import re
import sys
from tqdm import tqdm

def limpar_palavra(texto):    
    texto_sem_acento = unicodedata.normalize('NFKD', texto).encode('ASCII', 'ignore').decode('utf-8')
    texto_limpo = re.sub(r'[^a-zA-Z0-9]', '', texto_sem_acento)
    return texto_limpo

def gerar_wordlist_emails(arquivo_entrada, arquivo_saida, dominio):    
    if not dominio.startswith('@'):
        dominio = '@' + dominio

    emails_gerados = set()

    # Verifica se o arquivo de entrada realmente existe antes de começar
    if not os.path.exists(arquivo_entrada):
        print(f"Erro: O arquivo de entrada '{arquivo_entrada}' não foi encontrado.")
        sys.exit(1)

    try:
        print("Calculando o tamanho do arquivo...")
        with open(arquivo_entrada, 'r', encoding='utf-8') as f_in:
            total_linhas = sum(1 for _ in f_in)

        with open(arquivo_entrada, 'r', encoding='utf-8') as f_in:
            for linha in tqdm(f_in, total=total_linhas, desc="Gerando combinações", unit="linha"):
                linha_limpa = linha.strip()
                if not linha_limpa:
                    continue
                
                palavras = linha_limpa.split()
                palavras_limpas = [limpar_palavra(p.lower()) for p in palavras]
                palavras_limpas = [p for p in palavras_limpas if p]
                
                qtd_palavras = len(palavras_limpas)
                
                if qtd_palavras == 0:
                    continue

                if qtd_palavras == 1:
                    emails_gerados.add(f"{palavras_limpas[0]}{dominio}")
                    continue
                
                for r in range(1, qtd_palavras + 1):
                    for perm in itertools.permutations(palavras_limpas, r):
                        # 1. Combinação direta
                        emails_gerados.add("".join(perm) + dominio)
                        
                        # 2. Combinação com ponto
                        emails_gerados.add(".".join(perm) + dominio)
                        
                        # 3. Combinação com underline
                        emails_gerados.add("_".join(perm) + dominio)
                        
                        # 4. Combinação com a inicial da primeira palavra + resto
                        if r >= 2 and len(perm[0]) > 0:
                            inicial = perm[0][0]
                            resto = "".join(perm[1:])
                            emails_gerados.add(f"{inicial}{resto}{dominio}")
                            emails_gerados.add(f"{inicial}.{resto}{dominio}")

        print(f"\nSalvando os dados em '{arquivo_saida}'...")
        with open(arquivo_saida, 'w', encoding='utf-8') as f_out:
            for email in sorted(emails_gerados):
                f_out.write(email + '\n')
        
        print(f"Processo concluído com sucesso! {len(emails_gerados)} emails únicos foram gerados.")

    except Exception as e:
        print(f"Ocorreu um erro inesperado: {e}")

# --- Configuração do Argparse ---
if __name__ == "__main__":
    # Cria o parser descrevendo o que o programa faz
    parser = argparse.ArgumentParser(
        description="Gerador de wordlist de emails a partir de uma lista de nomes.",
        formatter_class=argparse.RawTextHelpFormatter
    )
    
    # Define os argumentos obrigatórios
    parser.add_argument("-i", "--input", required=True, help="Caminho para o arquivo txt de origem (ex: nomes.txt)")
    parser.add_argument("-o", "--output", required=True, help="Caminho para salvar o resultado (ex: emails.txt)")
    parser.add_argument("-d", "--domain", required=True, help="Domínio alvo (ex: empresa.com.br)")
    
    # Captura os argumentos digitados no terminal
    args = parser.parse_args()
    
    gerar_wordlist_emails(args.input, args.output, args.domain)