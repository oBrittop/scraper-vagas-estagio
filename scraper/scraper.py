import requests
from bs4 import BeautifulSoup
import pandas as pd
import time
import re

# CAMADA 1: Palavras fortes para o TÍTULO
palavras_titulo = ['dados', 'data', 'bi', 'analytics', 'ia', 'inteligência artificial', 'python', 'sql']

# CAMADA 2: Descrição (Hard Skills)
palavras_descricao = [
    'power bi', 'sql', 'python', 'machine learning', 'ciência de dados', 
    'engenharia de dados', 'aws', 'cloud', 'modelagem', 'scraping', 
    'estatística', 'estatisticas', 'tratamento de dados', 'análise de dados'
]

headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
}

dados_extraidos = []

for pagina in range(1, 26):
    url = f"https://www.vagas.com.br/vagas-de-dados?pagina={pagina}"
    print(f"🔎 Vasculhando a Página {pagina}...")
    
    try:
        resposta = requests.get(url, headers=headers)
        if resposta.status_code != 200:
            continue
            
        sopa = BeautifulSoup(resposta.text, 'html.parser')
        lista_de_vagas = sopa.find_all('li', class_='vaga') 
        
        if not lista_de_vagas:
            break

        for vaga in lista_de_vagas:
            elemento_titulo = vaga.find('a', class_='link-detalhes-vaga') 
            titulo = elemento_titulo.text.strip() if elemento_titulo else 'Sem título'
            
            elemento_descricao = vaga.find('div', class_='detalhes')
            descricao = elemento_descricao.text.strip() if elemento_descricao else ''
            
            titulo_minusculo = titulo.lower()
            descricao_minuscula = descricao.lower()

            vaga_valida = False
            
            # Tenta aprovar pelo título primeiro
            if any(re.search(r'\b' + re.escape(p) + r'\b', titulo_minusculo) for p in palavras_titulo):
                vaga_valida = True
            # Se o título falhou, tenta aprovar pelas hard skills na descrição
            elif any(re.search(r'\b' + re.escape(p) + r'\b', descricao_minuscula) for p in palavras_descricao):
                vaga_valida = True
                
            if not vaga_valida:
                continue # Rejeita a vaga e pula pra próxima
            # ----------------------------------------
            
            empresa = vaga.find('span', class_='emprVaga').text.strip() if vaga.find('span', class_='emprVaga') else 'Confidencial'
            local = ' '.join(vaga.find(class_='vaga-local').text.split()) if vaga.find(class_='vaga-local') else 'Não informado'
            data = ' '.join(vaga.find('span', class_='data-publicacao').text.split()) if vaga.find('span', class_='data-publicacao') else 'Não informada'
            
            dados_extraidos.append({
                'Titulo': titulo,
                'Empresa': empresa,
                'Local': local,
                'Data_Publicacao': data,
                'Descricao': ' '.join(descricao.split()) 
            })
            
        time.sleep(1)

    except Exception as e:
        print(f"❌ Erro: {e}")

if dados_extraidos:
    df = pd.DataFrame(dados_extraidos)
    df.to_csv('vagas_estagio_dados.csv', index=False, encoding='utf-8')
    print(f"\n🚀 Filtro blindado! {len(df)} vagas de alta qualidade salvas.")
else:
    print("\n⚠️ Nenhuma vaga encontrada.")