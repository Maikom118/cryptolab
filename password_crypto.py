import os
import base64
import getpass
from cryptography.fernet import Fernet, InvalidToken
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC

class PasswordCrypto:
    """
    Sistema Criptográfico baseado em Senha Humana protegida (Key Derivation)
    Agora com suporte a Arquivos.
    """

    def __init__(self, password: str, salt: bytes = None):
        self.salt = salt or os.urandom(16)
        
        kdf = PBKDF2HMAC(
            algorithm=hashes.SHA256(),
            length=32,
            salt=self.salt,
            iterations=480000, 
        )
        
        key = base64.urlsafe_b64encode(kdf.derive(password.encode('utf-8')))
        self.cipher_suite = Fernet(key)

    def encrypt_text(self, plain_text: str) -> bytes:
        cipher_text = self.cipher_suite.encrypt(plain_text.encode('utf-8'))
        return self.salt + cipher_text

    @classmethod
    def decrypt_text(cls, password: str, encrypted_data: bytes) -> str:
        if len(encrypted_data) <= 16:
            raise ValueError("Erro: Os dados parecem estar corrompidos ou pequenos demais.")
        
        salt = encrypted_data[:16]
        cipher_text = encrypted_data[16:]
        
        crypto = cls(password, salt=salt)
        
        try:
            decrypted_data = crypto.cipher_suite.decrypt(cipher_text)
            return decrypted_data.decode('utf-8')
        except InvalidToken:
            raise ValueError("❌ ACESSO NEGADO: Senha Incorreta!")

    def encrypt_file(self, filepath: str, output_filepath: str = None) -> str:
        """
        Lê um arquivo comum, criptografa todo o seu conteúdo e salva em um novo arquivo (normalmente com final .enc).
        """
        if not os.path.exists(filepath):
            raise FileNotFoundError(f"Arquivo não encontrado: {filepath}")
            
        if output_filepath is None:
            output_filepath = filepath + '.enc'
            
        with open(filepath, 'rb') as f:
            file_data = f.read()
            
        # Criptografamos o conteúdo inteiro do arquivo
        cipher_data = self.cipher_suite.encrypt(file_data)
        
        # Escrevemos no novo arquivo. Lembrando de colocar o "sal" nos 16 primeiros bytes!
        with open(output_filepath, 'wb') as f:
            f.write(self.salt + cipher_data)
            
        return output_filepath

    @classmethod
    def decrypt_file(cls, password: str, filepath: str, output_filepath: str = None) -> str:
        """
        Lê um arquivo criptografado, tenta validá-lo e o destranca com a senha.
        """
        if not os.path.exists(filepath):
            raise FileNotFoundError(f"Arquivo não encontrado: {filepath}")
            
        if output_filepath is None:
            # Tira o ".enc" ou ".protegido" padrão
            output_filepath = filepath.replace('.enc', '_liberado.txt')
            
        with open(filepath, 'rb') as f:
            encrypted_data = f.read()
            
        if len(encrypted_data) <= 16:
            raise ValueError("Erro: Arquivo corrompido ou muito pequeno.")
            
        # Separando o sal e a bagunça de bytes
        salt = encrypted_data[:16]
        cipher_data = encrypted_data[16:]
        
        # Testando a senha...
        crypto = cls(password, salt=salt)
        
        try:
            decrypted_data = crypto.cipher_suite.decrypt(cipher_data)
        except InvalidToken:
            raise ValueError("❌ ACESSO NEGADO: Senha Incorreta ou arquivo adulterado!")
            
        # Deu certo! Salvamos no formato legível novamente.
        with open(output_filepath, 'wb') as f:
            f.write(decrypted_data)
            
        return output_filepath

# ==========================================
# TESTE DE DEMONSTRAÇÃO COM ARQUIVOS !!
# ==========================================
if __name__ == "__main__":
    import time
    import sys

    while True:
        print("\n" + "="*60)
        print("🛡️ SISTEMA DE COFRE: PASTA SEGURA C/ SENHA MASCARADA 🛡️")
        print("="*60)
        print("1. Escrever um novo documento e guardar no Cofre")
        print("2. Acessar um documento já existente no Cofre")
        print("3. Sair")
        print("="*60)
        
        opcao = input("\nEscolha uma opção (1-3): ").strip()
        
        if opcao == '1':
            print("\n--- CRIANDO UM NOVO DOCUMENTO SECRETO ---")
            nome_doc = input("Qual será o nome deste documento? (ex: relatorio_financeiro): ").strip()
            if not nome_doc:
                print("❌ Nome inválido.")
                continue
                
            print("\nDigite o conteúdo secreto deste documento (Aperte ENTER para finalizar a linha):")
            conteudo = input("👉 ")
            
            nome_pasta = f"Cofre_{nome_doc}"
            
            # Cria a pasta segura se não existir
            if not os.path.exists(nome_pasta):
                os.mkdir(nome_pasta)
                
            senha_de_criacao = getpass.getpass("\nCrie uma SENHA para trancar a pasta (invisível 🕶️): ")
            
            # Instancia o motor com a permissão da senha e criptografa direto da memória para o arquivo
            motor_protecao = PasswordCrypto(senha_de_criacao)
            dados_trancados = motor_protecao.encrypt_text(conteudo)
            
            caminho_enc = os.path.join(nome_pasta, f"{nome_doc}.enc")
            
            # Salva o arquivo criptografado diretamente na pasta (o texto sem criptografia nunca encosta no seu HD)
            with open(caminho_enc, 'wb') as f:
                f.write(dados_trancados)
                
            print(f"\n[+] 📁 Uma Nova Pasta de Segurança foi criada: '{nome_pasta}'")
            print(f"[+] 🔒 Seu documento foi criptografado e salvo lá dentro como '{nome_doc}.enc'")
            print("Ninguém consegue ler o conteúdo dele sem a senha certa!")
            time.sleep(2)
            
        elif opcao == '2':
            print("\n--- ACESSANDO UM DOCUMENTO NO COFRE ---")
            nome_doc = input("Qual o nome do documento que deseja abrir? (ex: relatorio_financeiro): ").strip()
            
            nome_pasta = f"Cofre_{nome_doc}"
            caminho_enc = os.path.join(nome_pasta, f"{nome_doc}.enc")
            
            if not os.path.exists(caminho_enc):
                print(f"❌ Não foi possível encontrar o arquivo protegido em '{caminho_enc}'")
                time.sleep(1)
                continue
                
            print(f"\nTentando abrir '{caminho_enc}'...")
            
            tentativas = 3
            sucesso = False
            
            for i in range(tentativas):
                print(f"\n(Tentativa {i+1}/{tentativas})")
                senha_tentativa = getpass.getpass("Digite a SENHA para abri-lo (invisível 🕶️): ")
                
                try:
                    # Lemos o arquivo trancado
                    with open(caminho_enc, 'rb') as f:
                        dados_trancados = f.read()
                        
                    # Tentamos descriptografar o texto
                    texto_recuperado = PasswordCrypto.decrypt_text(senha_tentativa, dados_trancados)
                    
                    # Se não deu erro de ValueError, a senha estava certa!
                    # Salva uma versão legível na pasta para o usuário ver
                    caminho_liberado = os.path.join(nome_pasta, f"{nome_doc}_Aberto.txt")
                    with open(caminho_liberado, 'w', encoding='utf-8') as f:
                        f.write(texto_recuperado)
                    
                    print(f"\n✅ ACESSO PERMITIDO!")
                    print(f"O documento foi destrancado. Nós geramos uma versão para você ler!")
                    print(f"Local: 📄 {caminho_liberado}")
                    
                    print("\n" + "="*40)
                    print(f"CONTEÚDO DO DOCUMENTO:")
                    print("="*40)
                    print(texto_recuperado)
                    print("="*40 + "\n")
                    
                    sucesso = True
                    break # Interrompe as cobranças de senha
                    
                except ValueError as alerta:
                    print(f"\n{alerta}")
                    if i < tentativas - 1:
                        print(f"❌ Você ainda tem {tentativas - i - 1} chance(s).")
                    else:
                        print("🚨 BLOQUEADO: Número máximo de tentativas atingido!")
                        print("🔒 O arquivo continuou trancado!")
            
            if sucesso:
                input("Aperte ENTER para voltar ao Menu Principal...")
                
        elif opcao == '3':
            print("\nFechando o Sistema do Cofre. Segurança em primeiro lugar!")
            sys.exit(0)
            
        else:
            print("❌ Opção Inválida! Tente novamente.")

