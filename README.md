# CryptoLab 🔐

Um sistema de criptografia simétrica profissional desenvolvido em Python. O **CryptoLab** atua como um cofre virtual, permitindo que você crie documentos secretos e os armazene em pastas seguras protegidas por senha.

## 🚀 Funcionalidades

- **Cofre Virtual (Menu Interativo):** Interface limpa via terminal para iterar sobre a criação e abertura de documentos.
- **Criptografia de Nível Industrial:** Utiliza **AES-128 no modo CBC** com autenticação **SHA256 HMAC** (via biblioteca `cryptography` e módulo `Fernet`). Mutações ou adulterações por terceiros quebram o acesso imediatamente, assegurando integridade.
- **Derivação Forte de Chaves (PBKDF2HMAC):** Transforma senhas humanas "simples" em Hash inquebrável (Chave Matemática de 256 bits). Aplica **480.000 iterações** computacionais atreladas a um *Salt* aleatório, defletindo ataques de Força Bruta.
- **Tolerância a Ataques:** O destrancador nativo expulsa invasores e bloqueia o processo após **3 tentativas incorretas** de senha.
- **Blindagem de Input:** Máscara total da digitação de senha na tela (`getpass`).
- **Vazamento Zero:** O texto original processado diretamente fica transitando em memória (RAM) e é salvo em disco (HD) somente no seu formato embaralhado `.enc`.

## 🛠️ Instalação

1. Clone o repositório para o seu ambiente local:
   ```bash
   git clone https://github.com/SEU_USUARIO/cryptolab.git
   cd cryptolab
   ```

2. Instale as dependências externas exigidas:
   ```bash
   pip install -r requirements.txt
   ```

## 💻 Como Usar

Rode o script principal interativo de Cofre para acessar o Menu:
```bash
python password_crypto.py
```

- **Opção 1:** O programa pedirá um nome e os dados para o seu documento. Você ditará uma senha "invisível" que resultará na criação de um Cofre (uma pasta com seu arquivo `.enc` trancado dentro).
- **Opção 2:** O programa buscará a pasta pelo nome, pedirá sua senha e (se você não errar 3 vezes) desembaralhará o código, resgatando um arquivo de leitura para você. 
- **Opção 3:** Fecha o programa.

Para gerar e ler o PDF oficial com a documentação da arquitetura:
```bash
python gerar_pdf.py
```

## 📂 Arquitetura do Projeto

- `password_crypto.py` : Motor interativo final do Cofre (CLI), gerencia pastas e senhas derivadas.
- `crypto_system.py` : Algoritmo puro ilustrando o uso de criptografia engatilhada sem senha (para aplicações System-to-System via arquivo de chave `.key`).
- `gerar_pdf.py` : Script construído com a biblioteca ReportLab que exporta as explicações para um documento legível PDF.
- `requirements.txt` : Lista de bibliotecas essenciais (`cryptography`, `reportlab`).

## ⚠️ Observação sobre Recuperação de Dados
Este sistema baseia-se em segurança implacável. **Não há banco de dados de fallback, perguntas de segurança ou botão "Esqueci minha senha"**. Uma vez esquecida a senha que trancou o artefato no momento de sua criação, o conteúdo contido na Cifra `.enc` estará fundamentalmente perdido e irrecuperável. 
