import pandas as pd
from sqlalchemy import create_engine

print("Iniciando a limpeza e categorização dos dados...")

try:
    df = pd.read_csv('vagas_estagio_dados.csv')
except FileNotFoundError:
    print("Erro: O arquivo não foi encontrado.")
    exit()

tamanho_original = len(df)

# 1. FILTRO DE NÍVEL: Agora aceitamos Estágio E Júnior (incluindo abreviações como Jr)
df = df[df['Titulo'].str.contains('estágio|estagiári|junior|júnior|jr', case=False, na=False)]

# 2. A LISTA NEGRA: Mantemos a limpeza das áreas não relacionadas
palavras_proibidas = [
    'florestal', 'administração', 'administrativo', 'economia', 
    'suprimentos', 'logística', 'remuneração', 'enfermagem', 
    'delivery', 'produto'
]
padrao_proibido = '|'.join(palavras_proibidas)
df = df[~df['Titulo'].str.contains(padrao_proibido, case=False, na=False)]

# 3. CLASSIFICAÇÃO INTELIGENTE (O Upgrade para o Power BI)
# Função para rotular a vaga com base no título
def definir_nivel(titulo):
    titulo = str(titulo).lower()
    if 'estágio' in titulo or 'estagiári' in titulo:
        return 'Estágio'
    elif 'junior' in titulo or 'júnior' in titulo or 'jr' in titulo:
        return 'Júnior'
    return 'Não Identificado'

# Função para criar uma nova coluna chamada 'Nivel'
df['Nivel'] = df['Titulo'].apply(definir_nivel)

# 4. LIMPEZA DA COLUNA LOCAL
df['Local'] = df['Local'].apply(lambda x: str(x).split(' A empresa')[0].strip())

tamanho_final = len(df)

# 5. Salva o resultado
df.to_csv('vagas_limpas_powerbi.csv', index=False, encoding='utf-8')

print(f"Limpeza e categorização concluídas com sucesso!")
print(f"Vagas brutas raspadas: {tamanho_original}")
print(f"Vagas prontas para o Dashboard: {tamanho_final}")

# Mostra um pequeno resumo de quantas vagas ficaram de cada nível
print("\nResumo por Nível:")
print(df['Nivel'].value_counts())


# --- CONEXÃO COM O MYSQL ---
print("\nConectando ao banco de dados MySQL...")

# IMPORTANTE: Troque a palavra 'sua_senha_aqui' pela senha do root que você criou na instalação!
string_conexao = 'mysql+pymysql://root:sua_senha_aqui@localhost:3306/vagas_db'
engine = create_engine(string_conexao)

# O Pandas pega o DataFrame (df), cria a tabela 'vagas' no MySQL e insere tudo!
# if_exists='replace' garante que ele atualize a tabela toda vez que você rodar o script
df.to_sql('vagas', con=engine, if_exists='replace', index=False)

print("🚀 Dados inseridos com sucesso na tabela 'vagas' do MySQL!")