"""
Script para inicializar o banco de dados
Versão corrigida - carrega models apenas quando necessário
"""
import os
import sys

print("=" * 60)
print("INICIALIZANDO BANCO DE DADOS - ProvaAdapt")
print("=" * 60)
print()

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

try:
    print("1. Importando aplicação...")
    from app import create_app, db, init_models
    
    print("2. Criando aplicação Flask...")
    app = create_app()
    
    print("3. Configurando contexto da aplicação...")
    with app.app_context():
        print("4. Importando models...")
        init_models()
        
        print("5. Criando todas as tabelas no banco de dados...")
        db.create_all()
        
        print()
        print("=" * 60)
        print("✅ BANCO DE DADOS INICIALIZADO COM SUCESSO!")
        print("=" * 60)
        print()
        print("Tabelas criadas:")
        
        # Listar tabelas criadas
        from sqlalchemy import inspect
        inspector = inspect(db.engine)
        tables = inspector.get_table_names()
        
        for table in sorted(tables):
            print(f"  ✓ {table}")
        
        print()
        print("Total de tabelas:", len(tables))
        print()
        print("Próximo passo:")
        print("  Execute: rodar.bat")
        print("  Acesse: http://localhost:5000")
        print()
        print("=" * 60)

except Exception as e:
    print()
    print("=" * 60)
    print("❌ ERRO DURANTE INICIALIZAÇÃO")
    print("=" * 60)
    print()
    print(f"Erro: {type(e).__name__}")
    print(f"Mensagem: {str(e)}")
    print()
    print("Verificações:")
    print()
    print("1. MySQL está rodando no XAMPP?")
    print("   → Abra XAMPP Control Panel")
    print("   → Clique 'Start' em MySQL (deve ficar verde)")
    print()
    print("2. Banco 'prova_adapt' foi criado?")
    print("   → Acesse: http://localhost/phpmyadmin")
    print("   → Clique em 'Novo'")
    print("   → Nome: prova_adapt")
    print("   → Agrupamento: utf8mb4_unicode_ci")
    print("   → Clique 'Criar'")
    print()
    print("3. Arquivo .env está configurado?")
    print("   → Verifique: C:\\xampp\\htdocs\\ProvaAdapt\\.env")
    print("   → Deve ter: MYSQL_HOST=127.0.0.1")
    print("   →           MYSQL_USER=root")
    print("   →           MYSQL_PASSWORD=")
    print("   →           MYSQL_DB=prova_adapt")
    print()
    print("4. Dependências instaladas?")
    print("   → Execute: INSTALAR_COMPLETO.bat")
    print()
    print("=" * 60)
    print()
    
    import traceback
    print("Detalhes técnicos do erro:")
    print("-" * 60)
    traceback.print_exc()
    print("-" * 60)
    print()
    
    sys.exit(1)
