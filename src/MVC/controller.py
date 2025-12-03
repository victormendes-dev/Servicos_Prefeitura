import pandas as pd
from MVC.models         import Models
from datetime           import datetime
from database.scripts   import INSERT_SALES

class Controller:
    def __init__(self, var_objArquivo: pd.DataFrame, var_objCursor: object, var_objConexao: object):
        self.var_objArquivo = var_objArquivo
        self.var_objCursor  = var_objCursor
        self.var_objConexao = var_objConexao

    def inserir_banco(self):
        var_objModels = Models()
        lista_itens_sla = [item for _, item in self.var_objArquivo.iterrows()] 
        tabela_insert = []
        for itens in lista_itens_sla:
            tabela_insert_values = var_objModels.RESTAURANT_SALES_REPORT(itens[0], itens[1],itens[2],itens[3], itens[4], itens[5],itens[6]
                                     , itens[7],itens[8],itens[9]
                                    )
            tabela_insert.append(tabela_insert_values.to_tuple())

        self.var_objCursor.executemany(INSERT_SALES, tabela_insert)