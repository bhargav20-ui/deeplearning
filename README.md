# Deep Learning & Neural Network Notebooks

A collection of Jupyter notebooks covering introductory neural networks and common deep-learning architectures. Each notebook is a separate learning exercise; run them independently and review the first cells for required datasets and preprocessing.

## Notebook catalogue

| Topic | Notebook |
|---|---|
| Perceptrons and logic gates | [and_gate_hardcoded.ipynb](and_gate_hardcoded.ipynb), [and_gate_rdm.ipynb](and_gate_rdm.ipynb), [and_gate_trained_perceptron.ipynb](and_gate_trained_perceptron.ipynb) |
| OR gate | [or_gate_hardcoded.ipynb](or_gate_hardcoded.ipynb), [or_gate_rdm.ipynb](or_gate_rdm.ipynb) |
| XOR gate | [xor_gate_RI.ipynb](xor_gate_RI.ipynb) |
| Threshold activation | [thresholdfn.ipynb](thresholdfn.ipynb) |
| CNN architectures | [LeNet5.ipynb](LeNet5.ipynb), [AlexNet.ipynb](AlexNet.ipynb), [VGG.ipynb](VGG.ipynb) |
| Autoencoders | [Autoencoders.ipynb](Autoencoders.ipynb), [Denoising_Autoencoder.ipynb](Denoising_Autoencoder.ipynb), [Regularized_Deep_Autoencoder.ipynb](Regularized_Deep_Autoencoder.ipynb) |
| Sequence models | [RNN_Test_Classification.ipynb](RNN_Test_Classification.ipynb), [LSTM_Text_Classification.ipynb](LSTM_Text_Classification.ipynb) |

## Run locally

Use Python 3.10 or newer. Create an isolated environment:

Windows PowerShell:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install jupyterlab numpy pandas matplotlib scikit-learn tensorflow
jupyter lab
```

macOS / Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install jupyterlab numpy pandas matplotlib scikit-learn tensorflow
jupyter lab
```

Open the notebook you want to study and select the environment's Python kernel. Some deep-learning notebooks require TensorFlow and can be resource-intensive. Start with the smaller perceptron/logic-gate notebooks if you are using a laptop.

## Working with datasets

- Check each notebook's first cells for its dataset source and expected file path.
- Keep downloaded datasets outside Git unless redistribution is explicitly permitted.
- Update local paths in the notebook rather than committing machine-specific paths.
- Run all cells from top to bottom after restarting the kernel to verify reproducibility.

Run `python check_notebooks.py` to check the catalogue and notebook structure without executing any cells.

## Notes

This repository is a learning collection, not a packaged Python library or hosted application. The notebooks are intended to be explored and run individually. A notebook's presence does not by itself imply a benchmark result or production-ready model.

## Author

Bhargav · https://github.com/bhargav20-ui
