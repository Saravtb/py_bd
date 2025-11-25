import mysql.connector
from mysql.connector import Error

class GerenciadorConexao:
    """
    Classe para gerenciar a conexão com o banco de dados
    """
    _conexao = None
    
    @classmethod
    def conectar(cls):
        """
        Conecta ao banco de dados (singleton pattern)
        """
        try:
            if cls._conexao is None or not cls._conexao.is_connected():
                dbconfig = {
                    'host': '127.0.0.1',
                    'user': 'senai',
                    'password': '1234',
                    'database': 'senai',
                }
                cls._conexao = mysql.connector.connect(**dbconfig)
                print("✅ Conectado ao banco de dados!")
            return cls._conexao
        except(Exception, Error) as error:
            print('❌ Não conectou! ' + str(error))
            return None
    
    @classmethod
    def fechar_conexao(cls):
        """
        Fecha a conexão com o banco
        """
        if cls._conexao and cls._conexao.is_connected():
            cls._conexao.close()
            cls._conexao = None
            print("🔒 Conexão fechada")

def get_matriculas():
    """
    Função para obter todas as matrículas do banco
    """
    con = GerenciadorConexao.conectar()
    if con is None:
        print("❌ Sem conexão!")
        return []
        
    cursor = con.cursor()
    query = 'SELECT matricula FROM estudante ORDER BY matricula;'
    
    try:
        cursor.execute(query)
        resultados = cursor.fetchall()
        matriculas = [campo[0] for campo in resultados]
        return matriculas
    except(Exception, Error) as error:
        print('❌ Erro ao buscar matrículas: ' + str(error))
        return []
    finally:
        if cursor:
            cursor.close()

def create(estudante):
    """
    Função para criar/inserir estudantes no banco
    """
    con = GerenciadorConexao.conectar()
    if con is None:
        print("❌ Sem conexão!")
        return
        
    cursor = con.cursor()
    query = 'INSERT INTO estudante(matricula, nome) VALUES(%s, %s);'
    
    try:
        cursor.executemany(query, estudante)
        con.commit()
        print(f'✅ {cursor.rowcount} estudante(s) inserido(s) com sucesso!')
    except(Exception, Error) as error:
        print('❌ Erro ao inserir: '+ str(error))
    finally:
        if cursor:
            cursor.close()

def read():
    """
    Função para ler e exibir todos os estudantes
    """
    con = GerenciadorConexao.conectar()
    if con is None:
        print("❌ Sem conexão!")
        return
        
    cursor = con.cursor()
    query = 'SELECT * FROM estudante ORDER BY matricula;'
    
    try:
        cursor.execute(query)
        resultados = cursor.fetchall()
        
        print('\n' + "="*50)
        print("🎓 SENAI - LISTA DE ESTUDANTES")
        print("="*50)
        print("MATRÍCULA\tNOME")
        print("-"*50)
        
        if not resultados:
            print("📭 Nenhum estudante cadastrado")
        else:
            for campo in resultados:
                print(f"{campo[0]}\t\t{campo[1]}")
        
        print(f"\n📊 Total: {len(resultados)} estudante(s)")
        print("="*50)
            
    except(Exception, Error) as error:
        print('❌ Erro ao ler: ' + str(error))
    finally:
        if cursor:
            cursor.close()

def update(estudante):
    """
    Função para atualizar dados de um estudante
    """
    con = GerenciadorConexao.conectar()
    if con is None:
        print("❌ Sem conexão!")
        return
        
    cursor = con.cursor()
    query = 'UPDATE estudante SET nome = %s WHERE matricula = %s;'
    
    try:
        cursor.executemany(query, estudante)
        con.commit()
        print(f'✅ {cursor.rowcount} estudante(s) atualizado(s) com sucesso!')
    except(Exception, Error) as error:
        print('❌ Erro ao atualizar: '+ str(error))
    finally:
        if cursor:
            cursor.close()

def delete(matricula):
    """
    Função para deletar um estudante
    """
    con = GerenciadorConexao.conectar()
    if con is None:
        print("❌ Sem conexão!")
        return
        
    cursor = con.cursor()
    query = 'DELETE FROM estudante WHERE matricula = %s;'
    
    try:
        cursor.execute(query, (matricula,))
        con.commit()
        if cursor.rowcount > 0:
            print(f'✅ Estudante com matrícula {matricula} deletado com sucesso!')
        else:
            print(f'❌ Matrícula {matricula} não encontrada!')
    except(Exception, Error) as error:
        print('❌ Erro ao deletar: '+ str(error))
    finally:
        if cursor:
            cursor.close()

def adicionar_estudante():
    """
    Opção 1: Adicionar um estudante individual
    """
    print("\n" + "="*40)
    print("👤 ADICIONAR ESTUDANTE")
    print("="*40)
    
    matricula = input("Digite a matrícula (5 caracteres): ").strip()
    nome = input("Digite o nome: ").strip()
    
    if len(matricula) != 5:
        print("❌ Matrícula deve ter exatamente 5 caracteres!")
        return
    
    if not nome:
        print("❌ Nome não pode estar vazio!")
        return
        
    create([(matricula, nome)])

def adicionar_varios_estudantes():
    """
    Opção 2: Adicionar vários estudantes manualmente
    """
    print("\n" + "="*40)
    print("👥 ADICIONAR VÁRIOS")
    print("="*40)
    print("Digite 'sair' para finalizar")
    
    estudantes = []
    contador = 0
    
    while True:
        print(f"\nEstudante #{contador + 1}")
        matricula = input("Matrícula (5 chars) ou 'sair': ").strip()
        
        if matricula.lower() == 'sair':
            break
            
        if len(matricula) != 5:
            print("❌ Matrícula deve ter 5 caracteres!")
            continue
            
        nome = input("Nome: ").strip()
        
        if not nome:
            print("❌ Nome não pode estar vazio!")
            continue
            
        estudantes.append((matricula, nome))
        contador += 1
        print(f"✅ {nome} adicionado")
    
    if estudantes:
        print(f"\nAdicionando {len(estudantes)} estudante(s)...")
        create(estudantes)
    else:
        print("❌ Nenhum estudante adicionado")

def ver_estudantes():
    """
    Opção 3: Ver todos os estudantes
    """
    print("\n" + "="*40)
    print("📋 LISTA DE ESTUDANTES")
    print("="*40)
    read()

def atualizar_estudante():
    """
    Opção 4: Atualizar dados de um estudante
    """
    print("\n" + "="*40)
    print("✏️ ATUALIZAR ESTUDANTE")
    print("="*40)
    
    # Mostra matrículas disponíveis
    matriculas = get_matriculas()
    if not matriculas:
        print("❌ Nenhum estudante cadastrado para atualizar!")
        return
    
    print("📋 Matrículas disponíveis:")
    for i, matricula in enumerate(matriculas, 1):
        print(f"   {i}. {matricula}")
    
    matricula = input("\nDigite a matrícula do estudante: ").strip()
    
    if len(matricula) != 5:
        print("❌ Matrícula deve ter 5 caracteres!")
        return
    
    if matricula not in matriculas:
        print("❌ Matrícula não encontrada!")
        return
    
    novo_nome = input("Novo nome: ").strip()
    
    if not novo_nome:
        print("❌ Nome não pode estar vazio!")
        return
        
    update([(novo_nome, matricula)])

def deletar_estudante():
    """
    Opção 5: Deletar um estudante - COM LISTA DE MATRÍCULAS
    """
    print("\n" + "="*40)
    print("🗑️ DELETAR ESTUDANTE")
    print("="*40)
    
    # Obtém todas as matrículas do banco
    matriculas = get_matriculas()
    
    if not matriculas:
        print("❌ Nenhum estudante cadastrado para deletar!")
        return
    
    # Mostra a lista de matrículas disponíveis
    print("📋 MATRÍCULAS DISPONÍVEIS PARA DELETAR:")
    print("-" * 40)
    
    # Busca os nomes correspondentes para mostrar na lista
    con = GerenciadorConexao.conectar()
    if con is None:
        print("❌ Sem conexão!")
        return
        
    cursor = con.cursor()
    try:
        cursor.execute('SELECT matricula, nome FROM estudante ORDER BY matricula;')
        estudantes = cursor.fetchall()
        
        print("\n📝 LISTA COMPLETA:")
        print("-" * 40)
        for matricula, nome in estudantes:
            print(f"🎯 {matricula} - {nome}")
        print("-" * 40)
        
    except(Exception, Error) as error:
        print('❌ Erro ao buscar estudantes: ' + str(error))
        return
    finally:
        if cursor:
            cursor.close()
    
    # Pede a matrícula para deletar
    matricula = input("\nDigite a matrícula que deseja deletar: ").strip()
    
    if len(matricula) != 5:
        print("❌ Matrícula deve ter 5 caracteres!")
        return
    
    # Verifica se a matrícula existe
    if matricula not in matriculas:
        print("❌ Matrícula não encontrada na lista!")
        print("💡 Use a opção 3 para ver todos os estudantes")
        return
    
    # Mostra qual estudante será deletado
    cursor = con.cursor()
    try:
        cursor.execute('SELECT nome FROM estudante WHERE matricula = %s;', (matricula,))
        resultado = cursor.fetchone()
        nome_estudante = resultado[0] if resultado else "Desconhecido"
        
        print(f"\n⚠️  ATENÇÃO: Você vai deletar:")
        print(f"    Matrícula: {matricula}")
        print(f"    Nome: {nome_estudante}")
        
    except(Exception, Error) as error:
        print('❌ Erro ao buscar dados do estudante: ' + str(error))
        return
    finally:
        if cursor:
            cursor.close()
    
    # Confirmação final
    confirmacao = input(f"\n❓ TEM CERTEZA que deseja deletar? (s/n): ").strip().lower()
    
    if confirmacao == 's':
        delete(matricula)
    else:
        print("✅ Operação cancelada!")

def popular_tabela_exemplo():
    """
    Opção 6: Popular a tabela com dados de exemplo
    """
    print("\n" + "="*40)
    print("🎯 DADOS EXEMPLO")
    print("="*40)
    
    estudantes_exemplo = [
        ('10001', 'Ana Silva'),
        ('10002', 'Carlos Oliveira'),
        ('10003', 'Mariana Santos'),
        ('10004', 'João Pereira'),
        ('10005', 'Juliana Costa'),
        ('10006', 'Fernanda Lima'),
        ('10007', 'Ricardo Alves'),
        ('10008', 'Patrícia Rocha'),
        ('10009', 'Bruno Mendes'),
        ('10010', 'Camila Duarte')
    ]
    
    print("Dados de exemplo:")
    for matricula, nome in estudantes_exemplo:
        print(f"  {matricula} - {nome}")
    
    confirmacao = input("\nInserir 10 estudantes? (s/n): ").strip().lower()
    
    if confirmacao == 's':
        create(estudantes_exemplo)
    else:
        print("❌ Operação cancelada!")

def limpar_tela():
    """
    Limpa a tela do terminal
    """
    import os
    os.system('cls' if os.name == 'nt' else 'clear')

def menu_principal():
    """
    Menu principal do sistema
    """
    print("🚀 SISTEMA ACADÊMICO SENAI")
    print("📊 Conectando ao banco de dados...")
    
    # Testa a conexão inicial
    if GerenciadorConexao.conectar() is None:
        print("❌ Não foi possível conectar ao banco.")
        return
    
    while True:
        print("\n" + "="*45)
        print("🎓 MENU PRINCIPAL")
        print("="*45)
        print("1. 👤  Adicionar estudante")
        print("2. 👥  Adicionar vários")
        print("3. 📋  Ver estudantes")
        print("4. ✏️  Atualizar estudante")
        print("5. 🗑️  Deletar estudante")
        print("6. 🎯  Dados exemplo")
        print("7. 🚪  Sair")
        print("="*45)
        
        try:
            opcao = input("Escolha uma opção (1-7): ").strip()
            
            if opcao == '1':
                adicionar_estudante()
                
            elif opcao == '2':
                adicionar_varios_estudantes()
                    
            elif opcao == '3':
                ver_estudantes()
                
            elif opcao == '4':
                atualizar_estudante()
                
            elif opcao == '5':
                deletar_estudante()
                
            elif opcao == '6':
                popular_tabela_exemplo()
                
            elif opcao == '7':
                print("\n👋 Saindo do sistema...")
                GerenciadorConexao.fechar_conexao()
                print("Obrigado por usar o Sistema SENAI! 🎓")
                break
                
            else:
                print("❌ Opção inválida! Tente 1-7.")
            
            # Pausa antes de mostrar o menu novamente
            if opcao != '7':
                input("\nPressione Enter para continuar...")
                limpar_tela()
                
        except KeyboardInterrupt:
            print("\n\n⚠️  Programa interrompido pelo usuário")
            GerenciadorConexao.fechar_conexao()
            break

# Executar o sistema
if __name__ == "__main__":
    limpar_tela()
    menu_principal()