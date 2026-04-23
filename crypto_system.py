import os
from cryptography.fernet import Fernet
from cryptography.fernet import InvalidToken

class SymmetricCrypto:
    """
    Sistema Profissional de Criptografia Simétrica.
    Utiliza Fernet (garante criptografia AES em modo CBC com assinatura SHA256 HMAC).
    Isso não apenas esconde os dados, mas também garante que eles não foram adulterados.
    """
    
    def __init__(self, key: bytes = None):
        """
        Inicializa o sistema com uma chave. 
        Se nenhuma chave for fornecida, uma nova será gerada (ideal para o primeiro uso).
        """
        self.key = key or Fernet.generate_key()
        self.cipher_suite = Fernet(self.key)

    @staticmethod
    def generate_key() -> bytes:
        """Gera e retorna uma nova chave segura."""
        return Fernet.generate_key()

    def save_key(self, filepath: str) -> None:
        """
        Salva a chave em um arquivo para uso posterior.
        ATENÇÃO: Mantenha este arquivo seguro. Qualquer pessoa com a chave pode ler os dados.
        """
        with open(filepath, 'wb') as key_file:
            key_file.write(self.key)

    @classmethod
    def load_key(cls, filepath: str) -> 'SymmetricCrypto':
        """
        Lê uma chave de um arquivo e restabelece o sistema de criptografia.
        """
        if not os.path.exists(filepath):
            raise FileNotFoundError(f"Arquivo de chave não encontrado: {filepath}")
        
        with open(filepath, 'rb') as key_file:
            key = key_file.read()
        return cls(key)

    def encrypt_text(self, plain_text: str) -> bytes:
        """
        Criptografa uma string de texto.
        """
        # Converte a string (Unicode) para bytes antes de criptografar
        data = plain_text.encode('utf-8')
        return self.cipher_suite.encrypt(data)

    def decrypt_text(self, cipher_text: bytes) -> str:
        """
        Descriptografa dados de volta para string de texto.
        """
        try:
            decrypted_data = self.cipher_suite.decrypt(cipher_text)
            return decrypted_data.decode('utf-8')
        except InvalidToken:
            raise ValueError("Falha na descriptografia: Chave inválida ou dados corrompidos/adulterados.")

    def encrypt_file(self, filepath: str, output_filepath: str = None) -> str:
        """
        Criptografa um arquivo completo (PDFs, Imagens, Documentos, etc).
        """
        if not os.path.exists(filepath):
            raise FileNotFoundError(f"Arquivo não encontrado: {filepath}")
            
        if output_filepath is None:
            output_filepath = filepath + '.enc'
            
        with open(filepath, 'rb') as f:
            file_data = f.read()
            
        encrypted_data = self.cipher_suite.encrypt(file_data)
        
        with open(output_filepath, 'wb') as f:
            f.write(encrypted_data)
            
        return output_filepath

    def decrypt_file(self, filepath: str, output_filepath: str) -> str:
        """
        Descriptografa um arquivo e o salva na localização desejada.
        """
        if not os.path.exists(filepath):
            raise FileNotFoundError(f"Arquivo não encontrado: {filepath}")
            
        with open(filepath, 'rb') as f:
            encrypted_data = f.read()
            
        try:
            decrypted_data = self.cipher_suite.decrypt(encrypted_data)
        except InvalidToken:
            raise ValueError("Falha na descriptografia: Chave inválida ou arquivo corrompido/adulterado.")
            
        with open(output_filepath, 'wb') as f:
            f.write(decrypted_data)
            
        return output_filepath

# ==========================================
# TESTE DE DEMONSTRAÇÃO (EXEMPLO DE USO)
# ==========================================
if __name__ == "__main__":
    print("="*60)
    print("🔒 SISTEMA DE CRIPTOGRAFIA PROFISSIONAL (AES) INICIADO 🔒")
    print("="*60)

    # 1. Instanciando o Criptografador (Ele gera uma chave automaticamente)
    crypto = SymmetricCrypto()
    
    # 2. Salvando a chave gerada num arquivo
    key_path = "secret.key"
    crypto.save_key(key_path)
    print(f"\n[+] Nova chave gerada e salva com segurança no arquivo: {key_path}")

    # 3. Testando texto
    texto_secreto = "Senhas do banco, informações confidenciais do servidor."
    print(f"\n[*] Texto Original: '{texto_secreto}'")
    
    # Criptografando
    dado_seguro = crypto.encrypt_text(texto_secreto)
    print(f"[*] Texto Criptografado (em bytes): {dado_seguro[:50]}... (truncado)")
    
    # Vamos criar um "novo" sistema lendo a chave salva para simular o mundo real
    crypto_recuperado = SymmetricCrypto.load_key(key_path)
    
    # Descriptografando
    texto_recuperado = crypto_recuperado.decrypt_text(dado_seguro)
    print(f"[*] Texto Descriptografado: '{texto_recuperado}'")
    
    if texto_secreto == texto_recuperado:
        print("\n✅ SUCESSO: A criptografia e descriptografia do texto funcionaram sem falhas!")
        
    print("="*60)
    print("DICA: Use as funções encrypt_file() e decrypt_file() para proteger planilhas, PDFs e Imagens!")
