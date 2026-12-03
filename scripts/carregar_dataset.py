import fiftyone as fo

from config.settings import DATASET_DIR, DATASET_NAME


def carregar_dataset():
    if DATASET_DIR is None:
        raise ValueError(
            "DATASET_DIR nao configurado. Copie .env.example para .env "
            "e informe o caminho local da pasta de imagens."
        )

    if not DATASET_DIR.is_dir():
        raise FileNotFoundError(
            f"Diretorio do dataset nao encontrado ou indisponivel: {DATASET_DIR}"
        )

    if fo.dataset_exists(DATASET_NAME):
        dataset = fo.load_dataset(DATASET_NAME)
        print(f"Dataset existente carregado: {DATASET_NAME}")
    else:
        print(f"Importando imagens de: {DATASET_DIR}")
        dataset = fo.Dataset.from_dir(
            dataset_dir=str(DATASET_DIR),
            dataset_type=fo.types.ImageDirectory,
            name=DATASET_NAME,
            persistent=True,
        )
        print("Importacao concluida.")

    print(f"Nome: {dataset.name}")
    print(f"Total de imagens: {len(dataset)}")
    print(f"Persistente: {dataset.persistent}")
    return dataset


if __name__ == "__main__":
    carregar_dataset()
