import mysql.connector

conexao = mysql.connector.connect(
    host="localhost",
    user="root",
    password="1234",
    database="bdyoutube"
)

cursor = conexao.cursor()


#CRUD 

nome_produto = "todynho"
comando = f'DELETE FROM Vendas WHERE nome_produto = "{nome_produto}"'
cursor.execute(comando)
conexao.commit() #edita o banco de dados


#create

#'nome_produto="chocolate"
#'valor = 6
#'comando = f'INSERT INTO Vendas (nome_produto, valor) VALUES ("{nome_produto}", {valor})'
#'cursor.execute(comando)
#'conexao.commit()

#read

#comando = f'SELECT * FROM Vendas'
#cursor.execute(comando)
#conexao.commit() #edita o banco de dados
#resultado = cursor.fetchall() #ler o banco de dados
#print(resultado)

#UPDATE

# nome_produto = "todynho"
# valor = 67
# comando = f'UPDATE Vendas SET Valor = {valor} WHERE nome_produto = "{nome_produto}"'
# cursor.execute(comando)
# conexao.commit() #edita o banco de dados

#DELETE

cursor.close()
conexao.close()
