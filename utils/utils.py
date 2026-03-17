# project/utils/utils.py

import pandas as pd
import os

class Utils:
    """
    Clase con funciones de utilidad para leer y escribir datos en el proyecto.
    """
    @staticmethod
    def load_table(path: str) -> pd.DataFrame:
        """
        Carga una tabla desde una ruta de archivo CSV y la retorna como un DataFrame.
        """
        print(f"🔄 Cargando tabla desde: {path}")
        df = pd.read_csv(path)
        return df

    #@staticmethod
    #def save_dataframe(df: pd.DataFrame, path: str):
    #    """
    #    Guarda un DataFrame como un archivo CSV en la ruta especificada.
    #    """
    #    
    #    df.to_csv(path, index=False)
    #    print(f"💾 DataFrame guardado exitosamente en: {path}")

    @staticmethod
    def save_dataframe(df: pd.DataFrame, path: str, filename: str):
        import os
    
        os.makedirs(path, exist_ok=True)
    
        full_path = os.path.join(path, filename)
        df.to_csv(full_path, index=False)
    
        print(f"💾 DataFrame guardado exitosamente en: {full_path}")