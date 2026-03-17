# project/business_logic/integration.py

import pandas as pd

class IntegrationTransformer:
    """
    Transformador para la integración de datos de diferentes fuentes.
    """
    def integrate_data(self, transactions_df: pd.DataFrame, customers_df: pd.DataFrame, accounts_df: pd.DataFrame) -> pd.DataFrame:
        """
        Une los DataFrames de transacciones, clientes y cuentas según el nuevo esquema.

        Args:
            transactions_df (pd.DataFrame): DataFrame de transacciones.
            customers_df (pd.DataFrame): DataFrame de clientes.
            accounts_df (pd.DataFrame): DataFrame de cuentas.

        Returns:
            pd.DataFrame: Un único DataFrame con toda la información integrada.
        """
        print("🚀 Iniciando la integración de tablas...")
        
        # 1. Unir transacciones con clientes.
        # TODO: Realiza la unión entre 'transactions_df' y 'customers_df'. 
        # Deberás inferir la columna común a partir del diccionario de datos.
        merged_df = transactions_df.merge(
            customers_df,
            on="customer_id",
            how="left"
        )
        print(f"Shape después de unir con customers: {merged_df.shape}")

        # 2. Unir el resultado con cuentas.
        # TODO: Ahora, une 'merged_df' con 'accounts_df'.
        # Infiere la columna de unión y el tipo de join más adecuado para no perder transacciones.
        full_df = merged_df.merge(
            accounts_df,
            on="account_id",
            how="left"
        )
        print(f"Shape después de unir con accounts: {full_df.shape}")

        # 3. Validación de duplicados (adición proactiva)
        duplicates = full_df.duplicated().sum()
        if duplicates > 0:
            print(f"⚠️ Warning: existen {duplicates} filas duplicadas después de la integración")

        print("✅ Integración completada.")
        return full_df
