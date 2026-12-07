from pathlib import Path
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
OUTPUTS = ROOT / "outputs"
FIGURES = ROOT / "figures"

def prepare_directories() -> None:
    for folder in [DATA / "processed", OUTPUTS, FIGURES]:
        folder.mkdir(parents=True, exist_ok=True)

def save_plot(name: str) -> None:
    plt.tight_layout()
    plt.savefig(FIGURES / (name + ".png"), dpi=300, bbox_inches="tight")
    plt.show()
