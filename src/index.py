# Importanto bibliotecas importantes para o código!
import pandas as pd
import time
# Extraindo o Arquivo selecionado da API do Kaggle
from loguru                                  import logger
from Kaggle.get_arquivo                      import get_arquivo
from database.conn_POSTGRES.conn_postgres    import Connect_PgAdmin
from variaveis_globais.variaveis             import var_CaminhoArquivo
from MVC.controller                          import Controller

try:
    # Abrindo conexão com o banco postgres:
    conexao_banco = Connect_PgAdmin()

    # Recuperando o nome do Arquivo:
    var_objTupArquivo: tuple = get_arquivo() # Retorna o nome do arquivo e se ele existe ou não.

    start_time = time.time()

    if var_objTupArquivo[1] != True:
        # Adicionando os dados para uma queue visando inserção no banco postgres:
        var_objArquivo = pd.read_csv(f'{var_CaminhoArquivo}\{var_objTupArquivo[0]}', sep=',')

        try:
            # Atribuindo a conexão com o banco a uma variável:
            var_objConexao = conexao_banco.connect_postgres()

            # Abrindo conexão de cursor no banco postgres:
            var_objCursor = var_objConexao.cursor()

            # Chamando a controller para inserir os dados e passando os parâmetros necessários:
            var_listaTratamento = Controller(var_objArquivo, var_objCursor, var_objConexao)

            # Inserção de Dados em Banco
            var_listaTratamento.inserir_banco()
            
            # Informações adicionais sobre a execução do código:
            end_time = time.time()
            tempo_total = end_time - start_time
            formatted_time = round(tempo_total, 2)
            logger.info(f"foram inseridos os dados no Banco Postgres no tempo de: {formatted_time} segundos!")
            var_objConexao.commit() 

        except Exception as e:
            # Informações adicionais sobre a execução do código:
            end_time = time.time()
            tempo_total = end_time - start_time
            formatted_time = round(tempo_total, 2)
            logger.error(f"Ocorreu um erro ao tentar inserir os dados.{e}")
            logger.info(f"tempo total de execução: {formatted_time} segundos!")
            var_objConexao.rollback()
        
        finally:
          var_objCursor.close()
          var_objConexao.close()

    else:
        # Caso já tenha sido executado uma vez devido a natureza dos dados:
        end_time = time.time()
        tempo_total = end_time - start_time
        formatted_time = round(tempo_total, 2)
        logger.info(f"Os dados já existem dentro da tabela em banco. Tempo de execução total: {formatted_time}")

except Exception as excecao_global:
      # Caso tenha acontecido algo no inicio do projeto:
      logger.error(f"Erro ao tentar executar o código. O erro foi: {excecao_global}")

