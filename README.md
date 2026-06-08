# Download de Imagens LDCT-and-Projection-data

## Descrição

Este script realiza o download automático das imagens de tomografia computadorizada do dataset **LDCT-and-Projection-data** disponível no TCIA (The Cancer Imaging Archive).

O script consulta todas as séries da coleção, filtra apenas os exames de **abdômen** e seleciona somente as imagens reconstruídas de:

- Full Dose Images
- Low Dose Images

As imagens são organizadas automaticamente em pastas separadas para cada paciente.

## Estrutura Gerada

Após a execução, os dados serão armazenados no seguinte formato:

dados/
├── L001/
│ ├── full_dose/
│ └── low_dose/
├── L002/
│ ├── full_dose/
│ └── low_dose/
└── ...

## Como Funciona

1. Obtém a lista de séries da coleção `LDCT-and-Projection-data`.
2. Filtra apenas exames cujo campo `BodyPartExamined` é `ABDOMEN`.
3. Seleciona somente as séries:
   - `Full Dose Images`
   - `Low Dose Images`
4. Cria automaticamente as pastas de cada paciente.
5. Realiza o download das imagens DICOM para os diretórios correspondentes.

## Requisitos

- Python 3.8 ou superior
- Biblioteca `tcia_utils`
- Biblioteca `pandas`

## Instalação

Instale as dependências:

```bash
pip install tcia_utils pandas
```

## Como Executar

No terminal, navegue até a pasta do projeto e execute:

```bash
python main.py
```

## Saída

Ao finalizar, o programa exibirá:

```text
Download concluído!
```

e os arquivos estarão disponíveis dentro da pasta `dados/`.