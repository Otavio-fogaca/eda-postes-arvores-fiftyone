import argparse

import fiftyone as fo

from config.settings import DATASET_NAME, DEFAULT_SAMPLE_SIZE, RANDOM_SEED


def visualizar_dataset(sample_size=DEFAULT_SAMPLE_SIZE):
    if not fo.dataset_exists(DATASET_NAME):
        raise RuntimeError(
            "Dataset nao encontrado. Execute primeiro: "
            "uv run python -m scripts.carregar_dataset"
        )

    dataset = fo.load_dataset(DATASET_NAME)

    if sample_size and sample_size > 0:
        view = dataset.take(min(sample_size, len(dataset)), seed=RANDOM_SEED)
        print(f"Visualizando amostra de {len(view)} imagens.")
    else:
        view = dataset
        print(f"Visualizando todas as {len(dataset)} imagens.")

    session = fo.launch_app(view)
    print("FiftyOne App iniciado. Use Ctrl+C no terminal para encerrar.")
    session.wait()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Abre o dataset no FiftyOne App."
    )
    parser.add_argument(
        "--sample",
        type=int,
        default=DEFAULT_SAMPLE_SIZE,
        help="Numero de imagens aleatorias. Use 0 para todas.",
    )
    args = parser.parse_args()
    visualizar_dataset(args.sample)
