# project/main.py

import pandas as pd
from constants import (
    CUSTOMERS_PATH, 
    ACCOUNTS_PATH, 
    TRANSACTIONS_PATH,
    OUTPUT_PATH
)
from utils.utils import Utils
from business_logic.integration import IntegrationTransformer
from business_logic.cleaning import CleaningTransformer
from business_logic.feature_engineering import FeatureEngineeringTransformer

def main():
    try:
        """
        Función principal que ejecuta el pipeline de procesamiento de datos.
        """
        print("===== INICIO DEL PIPELINE DE PROCESAMIENTO DE DATOS BANCARIOS =====")

        # Paso 1: Lectura de Datos
        # TODO: Carga las tablas de 'accounts' y 'transactions' usando la función Utils.load_table()
        # y las constantes correspondientes.
        customers = Utils.load_table(CUSTOMERS_PATH)
        accounts = Utils.load_table(ACCOUNTS_PATH)
        transactions = Utils.load_table(TRANSACTIONS_PATH)

        print(f"Customers shape: {customers.shape}")
        print(f"Accounts shape: {accounts.shape}")
        print(f"Transactions shape: {transactions.shape}")

        # Instanciar los transformadores
        integrator = IntegrationTransformer()
        cleaner = CleaningTransformer()
        feature_creator = FeatureEngineeringTransformer()

        # Paso 2: Unión de Tablas
        integrated_data = integrator.integrate_data(transactions, customers, accounts)
        print(f"Integrated data shape: {integrated_data.shape}")
    
        # Paso 3: Limpieza de Datos
        cleaned_data = cleaner.clean_data(integrated_data)
        print(f"Cleaned data shape: {cleaned_data.shape}")

        # Paso 4: Ingeniería de Features
        final_feature_table = feature_creator.create_features(cleaned_data)

        # Paso 5: Guardar el resultado
        Utils.save_dataframe(final_feature_table, OUTPUT_PATH, "feature_table.csv")

        # TODO: Llama a la función Utils.save_dataframe() para guardar 'final_feature_table'.
        # Pasa la ruta de salida (OUTPUT_PATH) y un nombre de archivo, por ejemplo 'feature_table.csv'.
    

        print("\n===== PIPELINE COMPLETADO CON ÉXITO =====")
        print("\n📊 Muestra del Tablón de Features Final:")
        print(final_feature_table.head())
    
        print("\n📋 Información del Tablón Final:")
        final_feature_table.info()

    except Exception as e:
        print("❌ Error en el pipeline:", str(e))

if __name__ == "__main__":
    pd.set_option('display.max_columns', None)
    pd.set_option('display.width', 1000)
    main()
