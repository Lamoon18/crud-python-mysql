# CRUD em Python com MySQL

Implementação das quatro operações básicas de banco de dados (**Create, Read, Update, Delete**) integrando Python e MySQL/MariaDB.

## Tecnologias
* **Python 3** (`mysql-connector-python`)
* **MySQL / MariaDB**
* **MySQL Workbench**

## Estrutura do Banco de Dados
```sql
CREATE DATABASE bdyoutube;
USE bdyoutube;

CREATE TABLE Vendas (
    idVendas INT AUTO_INCREMENT PRIMARY KEY,
    nome_produto VARCHAR(45) NOT NULL,
    valor INT NOT NULL
);
```

## Como Executar
1. Instale o conector:
   ```bash
   pip install mysql-connector-python
   ```
2. Preencha `user` e `password` no arquivo `crud.py`.
3. Execute o script:
   ```bash
   python crud.py
   ```