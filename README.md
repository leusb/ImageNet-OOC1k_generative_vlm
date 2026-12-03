# ImageNet-OOC1k Generative VLM Pilot

A research pilot for evaluating generative vision-language models on ImageNet-OOC1k-style images. The notebook inspects object-in-context composites and tests LLaVA-1.5-7B object recognition and teacher-forced class scores.

## Run the notebook

Use Python 3.11 with Jupyter and the notebook dependencies (`torch`, `transformers`, `Pillow`, `pandas`, and `h5py`):

```bash
python -m pip install jupyterlab torch transformers pillow pandas h5py
jupyter lab 1_llava_pilot.ipynb
```

The notebook reads composites from `pilot_dataset/generated/composites/` and loads the LLaVA-1.5-7B model from Hugging Face. It selects CUDA, Apple Silicon (`mps`), or CPU automatically, using FP32 on CPU and FP16 on accelerators. Model weights require a substantial amount of memory.

## Data and helper

`pilot_dataset/` contains the small pilot dataset and generated composites used by the notebook. Larger ImageNet-related data may need to be obtained separately.

`create_subset.py` randomly selects five objects and five backgrounds by overwriting metadata files in `pilot_dataset/source/`. Run it only if you intend to change that source subset; keep a copy of the metadata if you need to preserve it.
