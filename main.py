from tcia_utils import nbia
import pandas as pd

series = nbia.getSeries(collection="LDCT-and-Projection-data")
df = pd.DataFrame(series)

# Filtra só imagens de abdômen (sem projeções)
abdomen = df[df['BodyPartExamined'] == 'ABDOMEN'].copy()
imagens = abdomen[abdomen['SeriesDescription'].isin(['Full Dose Images', 'Low Dose Images'])].copy()

# Baixa organizando por paciente e tipo
for _, row in imagens.iterrows():
    paciente = row['PatientID']
    tipo = 'full_dose' if row['SeriesDescription'] == 'Full Dose Images' else 'low_dose'
    caminho = f"./dados/{paciente}/{tipo}"

    nbia.downloadSeries(
        series_data=[row['SeriesInstanceUID']],
        input_type="list",
        path=caminho
    )

print("Download concluído!")