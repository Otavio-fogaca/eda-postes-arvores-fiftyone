# FiftyOne# EDA — Postes e Árvores com FiftyOne

Repositório para carregar, explorar e auditar imagens de postes e árvores usando FiftyOne, Python e `uv`.

O dataset original permanece no Google Drive compartilhado. Este repositório guarda apenas código, configuração e documentação — não coloque as imagens no Git.

## Requisitos

- macOS 
- Python 3.12
- `uv`
- Google Drive para Desktop instalado e com a pasta compartilhada acessível localmente

O FiftyOne deve ser instalado em uma versão de Python compatível. Este projeto declara Python `>=3.12,<3.14`.

## 1. Instalar uv

No macOS:

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

Feche e reabra o Terminal e confira:

```bash
uv --version
```

## 2. Preparar o ambiente

Clone o repositório e entre na pasta:

```bash
git clone <https://github.com/Otavio-fogaca/eda-postes-arvores-fiftyone>
cd eda-postes-arvores-fiftyone
```

Sincronize as dependências:

```bash
uv sync
```

O `uv sync` cria `.venv`, instala as dependências e gera/atualiza `uv.lock`

## 3. Configurar o Google Drive

A pasta compartilhada precisa estar disponível localmente pelo Google Drive para Desktop. No Finder, localize a pasta `imagens` de dentro da pasta do drive do projeto e copie seu caminho local.

Crie seu arquivo privado `.env`:

```bash
cp .env.example .env
```

Edite `.env` e substitua `DATASET_DIR` pelo caminho real, o valor atual presente no DATASET_DIR está daquela forma pois no meu mac eu deixei ele no desktop. 
Exemplo ilustrativo:

```env
FIFTYONE_DATASET_NAME=postes_arvores_eda
DATASET_DIR=/Users/seu_usuario/Library/CloudStorage/GoogleDrive-conta/.shortcut-targets-by-id/.../imagens
```

A pasta deve conter as imagens diretamente ou em subpastas, por exemplo:

```
imagens/
├── postes_poa_e_regiao/
└── postes_sp_e_regiao/
```

## 4. Importar ou carregar o dataset

Execute na raiz do projeto:

```bash
uv run python -m scripts.carregar_dataset
```

Na primeira execução, as imagens serão importadas para um dataset persistente do FiftyOne. Nas execuções seguintes, o script carrega o dataset existente em vez de recriá-lo.

**Importante:** o FiftyOne mantém seu banco de dados local. Os arquivos de imagem continuam na pasta do Google Drive; o banco local não é compartilhado automaticamente com quem clonar o repositório.

Se precisar atualizar a composição do dataset depois de adicionar/remover imagens no Drive, será necessário planejar uma sincronização ou recriar o dataset. Não apague o dataset existente sem confirmar que deseja fazê-lo.

## 5. Calcular metadados

```bash
uv run python -m scripts.calcular_metadados
```

Isso calcula metadados como dimensões e canais de imagem para as amostras. A operação pode levar algum tempo dependendo da disponibilidade dos arquivos no Drive.

## 6. Abrir o FiftyOne App

Amostra aleatória de 100 imagens (padrão):

```bash
uv run python -m scripts.visualizar_dataset
```

Amostra de 200 imagens:

```bash
uv run python -m scripts.visualizar_dataset --sample 200
```

Dataset completo:

```bash
uv run python -m scripts.visualizar_dataset --sample 0
```

O terminal exibirá o endereço local do FiftyOne App. Para encerrar, pressione `Ctrl+C` no terminal.

## 7. Fluxo sugerido de EDA

1. Auditoria visual: observar visibilidade de postes/árvores, ângulos, distância e contexto.
2. Metadados: verificar resolução, proporção, canais e formatos.
3. Qualidade: investigar blur, iluminação, obstruções e imagens corrompidas.
4. Redundância: procurar duplicatas e imagens visualmente semelhantes.
5. Representatividade: identificar cenários presentes e ausentes.
6. Anotação: definir rótulos e critérios para contato/interferência antes de treinar modelos.

Tags do FiftyOne podem ser usadas para triagem exploratória (ex.: `possible_contact`, `motion_blur`, `ambiguous`). Elas não substituem labels estruturados de treinamento, como bounding boxes ou máscaras.

## Estrutura do projeto

```text
eda-postes-arvores-fiftyone/
├── config/
│   └── settings.py
├── scripts/
│   ├── carregar_dataset.py
│   ├── calcular_metadados.py
│   └── visualizar_dataset.py
├── notebooks/
├── reports/
│   ├── figures/
│   └── analysis/
├── .env.example
├── .gitignore
├── .python-version
├── pyproject.toml
└── README.md
```

## Observações

- Não versionar `.venv/`, `.env`, imagens ou banco de dados local do FiftyOne.
- O `uv.lock` deve ser versionado.
- Cada colaborador precisa ter acesso ao Drive e configurar seu próprio `DATASET_DIR`.
- Se os arquivos do Drive estiverem apenas na nuvem, o acesso pode provocar downloads sob demanda e tornar a análise mais lenta.
