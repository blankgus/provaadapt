import pymysql
import sys

def test_mysql_connection():
    print("=" * 60)
    print("TESTE DE CONEXÃO MYSQL - ProvaAdapt")
    print("=" * 60)
    
    # Teste com porta 3306
    print("\n🔍 Testando porta 3306...")
    test_port(3306)
    
    # Teste com porta 3307
    print("\n🔍 Testando porta 3307...")
    test_port(3307)
    
    print("\n" + "=" * 60)

def test_port(port):
    configs = [
        {'host': '127.0.0.1', 'user': 'root', 'password': ''},
        {'host': 'localhost', 'user': 'root', 'password': ''},
    ]
    
    for config in configs:
        try:
            print(f"\n   Host: {config['host']}, Porta: {port}, User: {config['user']}")
            
            connection = pymysql.connect(
                host=config['host'],
                port=port,
                user=config['user'],
                password=config['password'],
                connect_timeout=3
            )
            
            print(f"   ✅ CONEXÃO BEM-SUCEDIDA!")
            print(f"   📊 Servidor MySQL: {connection.get_server_info()}")
            
            # Lista bancos de dados
            cursor = connection.cursor()
            cursor.execute("SHOW DATABASES")
            databases = cursor.fetchall()
            
            print(f"   📁 Bancos de dados disponíveis:")
            for db in databases:
                if db[0] == 'prova_adapt':
                    print(f"      ✅ {db[0]} (ENCONTRADO!)")
                else:
                    print(f"      - {db[0]}")
            
            # Verifica se banco prova_adapt existe
            db_exists = any(db[0] == 'prova_adapt' for db in databases)
            
            if not db_exists:
                print(f"\n   ⚠️  Banco 'prova_adapt' NÃO EXISTE!")
                print(f"   💡 Crie o banco executando:")
                print(f"      CREATE DATABASE prova_adapt CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;")
            
            connection.close()
            
            print(f"\n   ✨ CONFIGURAÇÃO RECOMENDADA PARA .env:")
            print(f"   MYSQL_HOST={config['host']}")
            print(f"   MYSQL_USER={config['user']}")
            print(f"   MYSQL_PASSWORD={config['password'] or '(vazio)'}")
            print(f"   MYSQL_PORT={port}")
            print(f"   MYSQL_DB=prova_adapt")
            
            return True
            
        except pymysql.err.OperationalError as e:
            error_code = e.args[0]
            if error_code == 2003:
                print(f"   ❌ Não foi possível conectar (servidor não está rodando)")
            elif error_code == 1045:
                print(f"   ❌ Acesso negado (senha incorreta)")
            else:
                print(f"   ❌ Erro: {e}")
        except Exception as e:
            print(f"   ❌ Erro: {e}")
    
    return False

if __name__ == "__main__":
    try:
        test_mysql_connection()
        print("\n✅ Teste concluído!\n")
    except KeyboardInterrupt:
        print("\n\n❌ Teste interrompido pelo usuário.\n")
        sys.exit(1)
