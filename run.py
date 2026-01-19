"""
Ponto de entrada principal do ProvaAdapt
Executa: python run.py
"""
from app import create_app, db, init_models
import os

# Cria aplicação Flask
app = create_app()

# Importa models dentro do app context
with app.app_context():
    init_models()
    
    # Cria tabelas se não existirem
    db.create_all()
    print("✓ Banco de dados inicializado")

if __name__ == '__main__':
    print("=" * 80)
    print("PROVAADAPT - Sistema de Adaptação de Provas")
    print("=" * 80)
    print(f"Ambiente: {os.getenv('FLASK_ENV', 'development')}")
    print(f"Banco de dados: MySQL")
    print(f"URL: http://localhost:5000")
    print("=" * 80)
    print()
    
    # Inicia servidor
    app.run(
        host='0.0.0.0',
        port=5000,
        debug=True
    )
