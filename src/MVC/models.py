from datetime import date, datetime
class Models:
    class RESTAURANT_SALES_REPORT:
        def __init__(self, item_id: int , column_dt_transaction: date, column_item_name:str ,column_item_type: str
             , column_item_price:float , column_qtd_customers_orders: int , column_transaction_amont: float, column_transaction_type: str 
             , column_gender: str, column_time_of_sale: str):
             
                self.item_id                     = item_id                    
                self.column_dt_transaction       = self.tratar_data(column_dt_transaction)      
                self.column_item_name            = column_item_name           
                self.column_item_type            = column_item_type           
                self.column_item_price           = column_item_price          
                self.column_qtd_customers_orders = column_qtd_customers_orders
                self.column_transaction_amont    = column_transaction_amont   
                self.column_transaction_type     = column_transaction_type    
                self.column_gender               = column_gender              
                self.column_time_of_sale         = column_time_of_sale

        def tratar_data(self, dt_transaction):
            if isinstance(dt_transaction, str) and dt_transaction.count('-') == 2:
                return dt_transaction
            else:
                dt_transaction_form = datetime.strptime(str(dt_transaction), "%m/%d/%Y").strftime("%d-%m-%Y")
                return dt_transaction_form
            
        def to_tuple(self):
            return (
                self.item_id,
                self.column_dt_transaction,
                self.column_item_name,
                self.column_item_type,
                self.column_item_price,
                self.column_qtd_customers_orders,
                self.column_transaction_amont,
                self.column_transaction_type,
                self.column_gender,
                self.column_time_of_sale
            )
     

