import os
from kaggle.api.kaggle_api_extended import KaggleApi
from loguru                         import logger

def get_arquivo():
    var_booArquivo = False

    obj_KaggleAPI = KaggleApi()

    var_CaminhoArquivo      = r'C:\Users\victo\OneDrive\Desktop\API - POWER BI - POSTGRES\src\repositories'
    
    file_path = "https://www.kaggle.com/datasets/rajatsurana979/fast-food-sales-report"

    obj_KaggleAPI.authenticate()

    obj_arquivo = obj_KaggleAPI.dataset_download_file( 
                                     dataset   ='rajatsurana979/fast-food-sales-report'
                                   , file_name ='Balaji Fast Food Sales.csv'
                                   , path      = var_CaminhoArquivo
                                   )
    
    if obj_arquivo is False:
        logger.info("O arquivo já existe na Pasta!")
        var_booArquivo = True
        
    else:
        logger.info("O arquivo não existe e precisará baixa-lo novamente!")
    
    var_ListNomeArquivo      = os.listdir(var_CaminhoArquivo)
    var_strNomeArquivo       = var_ListNomeArquivo[0]
    return var_strNomeArquivo, var_booArquivo