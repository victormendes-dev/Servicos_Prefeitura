INSERT_SALES = """
    INSERT INTO restaurant_sales_report(
        order_id
      , dt_transaction
      , item_name
      , item_type
      , item_price
      , qtd_customers_orders
      , transaction_amont
      , transaction_type
      , gender
      , time_of_sale
    ) VALUES (
        %s, %s, %s, %s, %s, %s, %s, %s, %s, %s
    )
"""