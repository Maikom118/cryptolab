import os
from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_JUSTIFY

file_name = "Explicacao_Passo_a_Passo_Criptografia.pdf"

# Configuração da página e estilos
doc = SimpleDocTemplate(file_name, pagesize=A4, rightMargin=60, leftMargin=60, topMargin=60, bottomMargin=40)
styles = getSampleStyleSheet()

# Criar um estilo justificado e limpo para o texto
estilo_texto = ParagraphStyle(
    name='Justify',
    parent=styles['Normal'],
    alignment=TA_JUSTIFY,
    fontSize=11,
    leading=15,
    spaceBefore=5,
    spaceAfter=10
)

estilo_titulo = ParagraphStyle(
    name='Titulo',
    parent=styles['Heading1'],
    fontSize=18,
    spaceBefore=0,
    spaceAfter=20,
    alignment=1 # Center
)

estilo_subtitulo = ParagraphStyle(
    name='Subtitulo',
    parent=styles['Heading2'],
    fontSize=14,
    spaceBefore=15,
    spaceAfter=10
)

conteudo = []

def add_title(text):
    conteudo.append(Paragraph(text, estilo_titulo))

def add_subtitle(text):
    conteudo.append(Paragraph(text, estilo_subtitulo))

def add_texto(text):
    conteudo.append(Paragraph(text, estilo_texto))

# ================= CONTENT =================
add_title("Como Funciona o Seu Sistema de Criptografia Passo a Passo")

add_texto("Este documento explica a engenharia por trás do arquivo password_crypto.py criado no nosso projeto. "
          "O algoritmo atua como um 'Cofre Virtual' para pastas, utilizando os padrões da indústria (AES de 128 bits e "
          "PBKDF2HMAC) para proteção brutal contra ataques de invasores e vazamentos.")

add_subtitle("1. O Motor Matemático (Derivação da Chave)")
add_texto("Quando você cria uma senha comum (como 'senhasecreta'), ela costuma ser muito fraca para defender o arquivo "
          "de ataques de Força Bruta por computadores velozes. Para resolver isso, usamos o algoritmo PBKDF2HMAC. "
          "Ele pega a sua senha humana e a mistura com um 'Salt' (um sal, que é uma porção de bytes aleatórios usados "
          "para garantir que senhas iguais nunca gerem cofres iguais). Em seguida, ele embaralha a senha com funções matemáticas "
          "480.000 vezes. O resultado é a sua verdadeira Chave Mestra inquebrável.")

add_subtitle("2. A Opção 1: Criando a Pasta e Escondendo (Criptografando)")
add_texto("No nosso Menu Interativo, quando você digita um nome de documento, o programa executa o comando 'os.mkdir()' "
          "para criar uma nova pasta visível (ex: Cofre_projetosecreto).")
add_texto("A mágica real é que o seu texto em momento algum é salvo puro no HD (Disco Rígido). Ele é trancado diretamente "
          "na memória rápida do computador pela função encrypt_text(). O resultado dessa função começa com os 16 bytes do "
          "mesmo 'Salt' citado acima e então milhares de bytes bagunçados e ilegíveis que representam a sua mensagem. "
          "Isso é salvo em um arquivo '.enc' e depositado dentro da pasta que foi criada.")

add_subtitle("3. O Teste da Fechadura (Descriptografia)")
add_texto("Seus dados trancados não contém um arquivo com a chave mestra anotada — aliás, nós a esquecemos de propósito "
          "ao fechar o programa e só mantemos o 'Salt' e os dados! Quando você tenta ler depois, a rotina de descriptografia "
          "primeiro arranca o 'Salt' da fechadura. Em seguida, ela aplica as mesmas 480.000 transformações matemáticas "
          "contra a senha que você acabou de digitar.")
add_texto("Se a chave mestra recriada for idêntica à que foi usada pra trancar, a biblioteca Fernet destranca a bagunça "
          "retornando o arquivo para texto. Caso você digite algo levemente diferente, o sistema não entende, lança um "
          "alerta de Token Inválido e nega o funcionamento das engrenagens.")

add_subtitle("4. O Sistema de Defesa de 3 Tentativas")
add_texto("Ao ir na Opção 2 para abrir um cofre, existe um 'software lock'. Um módulo de repetição programado em Python "
          "com a instrução 'for i in range(3):'. Ou seja: O programa vai ficar pedindo a senha num laço de no máximo 3 giros. "
          "Se você falhar todas, o alarme de segurança (ValueError) engatilha e corta a operação para fora do laço com a ordem de "
          "BLOQUEIO. Se você acertar na primeira ou segunda, o comando 'break' interrompe a cobrança e o texto liberto (descriptografado) "
          "é salvo no HD temporariamente para você poder ler.")

add_subtitle("Resumo Técnico")
add_texto("Nosso código é escalável, invisível ao digitar as senhas graças a biblioteca 'getpass', criptografa "
          "em modo CBC (Garantindo que duas partes da mensagem não fiquem com padrões repetidos que um olho treinado decifraria) "
          "e valida autenticação de assinatura para que, se um hacker tentar adicionar uma única letra falsa "
          "nos dados embaralhados no seu HD, o destrancamento não seja efetuado e apite uma corrupção dos dados.")

doc.build(conteudo)
