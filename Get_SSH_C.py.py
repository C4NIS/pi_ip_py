import paramiko
import socket
import sys

# --- CONFIGURAÇÕES ---
# ⚠️ SUBSTITUA ESTA LISTA PELOS IPs ATIVOS ENCONTRADOS PELO NMAP ⚠️
IP_LIST = [

]
SSH_USER = 'c4nis'
# ATENÇÃO: É mais seguro usar chaves, mas para o teste, a senha é necessária.
SSH_PASSWORD = 'Macaco505' 
SSH_PORT = 22
# --- FIM CONFIGURAÇÕES ---

def test_ssh_connection(ip_address, username, password, port):
    """Tenta conectar via SSH no IP fornecido e imprime o resultado."""
    
    client = paramiko.SSHClient()
    client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
    
    print(f"\n[🔄 Tentando conexão SSH em: {ip_address} na porta {port}]")
    
    try:
        client.connect(
            hostname=ip_address,
            port=port,
            username=username,
            password=password,
            timeout=5
        )
        # --- SUCESSO! ---
        print("="*60)
        print(f"✅ SUCESSO! Conexão estabelecida com {ip_address}")
        print(f"  -> ESTE É O SEU RASPBERRY PI (ou outro dispositivo com a mesma credencial!)")
        
        # Executar comando para confirmar o hostname
        stdin, stdout, stderr = client.exec_command('hostname')
        hostname = stdout.read().decode().strip()
        print(f"  -> Hostname retornado: {hostname}")
        print("="*60)
        
        # Se for bem-sucedido, o Pi foi encontrado.
        return True 
        
    except paramiko.AuthenticationException:
        print(f"❌ FALHA DE AUTENTICAÇÃO: IP {ip_address} respondeu, mas a senha está incorreta para '{username}'.")
    except paramiko.SSHException as e:
        print(f"❌ ERRO SSH: O IP {ip_address} não é um servidor SSH válido ou erro de negociação: {e}")
    except socket.timeout:
        print(f"❌ TEMPO ESGOTADO: O IP {ip_address} não respondeu à tentativa de conexão SSH.")
    except socket.error as e:
        print(f"❌ ERRO DE CONEXÃO: O IP {ip_address} está ativo, mas a porta {port} está fechada.")
    finally:
        client.close()
        
    return False

def run_batch_test(ip_list, user, password, port):
    """Itera sobre a lista de IPs e testa a conexão."""
    
    pi_found = False
    
    for ip in ip_list:
        if test_ssh_connection(ip, user, password, port):
            pi_found = True
            # Se você quiser parar assim que o Pi for encontrado, descomente a linha abaixo:
            # break 
            
    print("\n--- Teste de Lote Concluído ---")
    if not pi_found:
        print("Nenhum Raspberry Pi foi acessado com sucesso usando as credenciais fornecidas.")

if __name__ == "__main__":
    if SSH_PASSWORD == 'SUA_SENHA_AQUI':
        print("❌ ERRO: Por favor, edite o script e insira sua senha em SSH_PASSWORD.")
        sys.exit(1)
        
    run_batch_test(IP_LIST, SSH_USER, SSH_PASSWORD, SSH_PORT)