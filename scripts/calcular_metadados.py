import fiftyone as fo

from config.settings import DATASET_NAME


def calcular_metadados():
    if not fo.dataset_exists(DATASET_NAME):
        raise RuntimeError(
            "Dataset nao encontrado. Execute primeiro: "
            "uv run python -m scripts.carregar_dataset"
        )

    dataset = fo.load_dataset(DATASET_NAME)
    print(f"Calculando metadados para {len(dataset)} imagens...")
    dataset.compute_metadata()

    print("Metadados calculados.")
    if len(dataset):
        print("Exemplo:")
        print(dataset.first().metadata)


if __name__ == "__main__":
    calcular_metadados()
