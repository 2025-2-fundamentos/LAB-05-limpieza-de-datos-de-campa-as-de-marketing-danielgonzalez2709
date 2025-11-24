"""
Escriba el codigo que ejecute la accion solicitada.
"""

# pylint: disable=import-outside-toplevel


def clean_campaign_data():
    """
    En esta tarea se le pide que limpie los datos de una campaña de
    marketing realizada por un banco, la cual tiene como fin la
    recolección de datos de clientes para ofrecerls un préstamo.

    La información recolectada se encuentra en la carpeta
    files/input/ en varios archivos csv.zip comprimidos para ahorrar
    espacio en disco.

    Usted debe procesar directamente los archivos comprimidos (sin
    descomprimirlos). Se desea partir la data en tres archivos csv
    (sin comprimir): client.csv, campaign.csv y economics.csv.
    Cada archivo debe tener las columnas indicadas.

    Los tres archivos generados se almacenarán en la carpeta files/output/.

    client.csv:
    - client_id
    - age
    - job: se debe cambiar el "." por "" y el "-" por "_"
    - marital
    - education: se debe cambiar "." por "_" y "unknown" por pd.NA
    - credit_default: convertir a "yes" a 1 y cualquier otro valor a 0
    - mortage: convertir a "yes" a 1 y cualquier otro valor a 0

    campaign.csv:
    - client_id
    - number_contacts
    - contact_duration
    - previous_campaing_contacts
    - previous_outcome: cmabiar "success" por 1, y cualquier otro valor a 0
    - campaign_outcome: cambiar "yes" por 1 y cualquier otro valor a 0
    - last_contact_day: crear un valor con el formato "YYYY-MM-DD",
        combinando los campos "day" y "month" con el año 2022.

    economics.csv:
    - client_id
    - const_price_idx
    - eurobor_three_months



    """
    import os
    import zipfile
    import pandas as pd
    from glob import glob

    # Crear directorio de salida si no existe
    os.makedirs("files/output", exist_ok=True)

    # Leer todos los archivos CSV comprimidos
    input_files = glob("files/input/*.csv.zip")

    # Lista para almacenar todos los dataframes
    dataframes = []

    for zip_file in input_files:
        with zipfile.ZipFile(zip_file, 'r') as zf:
            # Obtener el nombre del archivo CSV dentro del ZIP
            csv_filename = zf.namelist()[0]
            # Leer el CSV directamente desde el ZIP
            with zf.open(csv_filename) as csv_file:
                df = pd.read_csv(csv_file)
                dataframes.append(df)

    # Concatenar todos los dataframes
    data = pd.concat(dataframes, ignore_index=True)

    # ========== CLIENT.CSV ==========
    client = pd.DataFrame()
    client['client_id'] = data['client_id']
    client['age'] = data['age']

    # Limpiar job: cambiar "." por "" y "-" por "_"
    client['job'] = data['job'].str.replace('.', '', regex=False).str.replace('-', '_')

    client['marital'] = data['marital']

    # Limpiar education: cambiar "." por "_" y "unknown" por pd.NA
    client['education'] = data['education'].str.replace('.', '_', regex=False)
    client['education'] = client['education'].replace('unknown', pd.NA)

    # credit_default: "yes" -> 1, otros -> 0
    client['credit_default'] = (data['credit_default'] == 'yes').astype(int)

    # mortgage: "yes" -> 1, otros -> 0
    client['mortgage'] = (data['mortgage'] == 'yes').astype(int)

    # Guardar client.csv
    client.to_csv("files/output/client.csv", index=False)

    # ========== CAMPAIGN.CSV ==========
    campaign = pd.DataFrame()
    campaign['client_id'] = data['client_id']
    campaign['number_contacts'] = data['number_contacts']
    campaign['contact_duration'] = data['contact_duration']
    campaign['previous_campaign_contacts'] = data['previous_campaign_contacts']

    # previous_outcome: "success" -> 1, otros -> 0
    campaign['previous_outcome'] = (data['previous_outcome'] == 'success').astype(int)

    # campaign_outcome: "yes" -> 1, otros -> 0
    campaign['campaign_outcome'] = (data['campaign_outcome'] == 'yes').astype(int)

    # last_contact_date: combinar day y month con año 2022 en formato YYYY-MM-DD
    # Convertir nombres de meses a números
    month_map = {
        'jan': 1, 'feb': 2, 'mar': 3, 'apr': 4, 'may': 5, 'jun': 6,
        'jul': 7, 'aug': 8, 'sep': 9, 'oct': 10, 'nov': 11, 'dec': 12
    }

    month_num = data['month'].map(month_map)
    day_num = data['day']

    # Crear fecha en formato YYYY-MM-DD
    campaign['last_contact_date'] = pd.to_datetime(
        dict(year=2022, month=month_num, day=day_num)
    ).dt.strftime('%Y-%m-%d')

    # Guardar campaign.csv
    campaign.to_csv("files/output/campaign.csv", index=False)

    # ========== ECONOMICS.CSV ==========
    economics = pd.DataFrame()
    economics['client_id'] = data['client_id']
    economics['cons_price_idx'] = data['cons_price_idx']
    economics['euribor_three_months'] = data['euribor_three_months']

    # Guardar economics.csv
    economics.to_csv("files/output/economics.csv", index=False)

    return


if __name__ == "__main__":
    clean_campaign_data()
