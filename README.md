# Use a Pre-trained Image Classifier to Identify Dog Breeds

Submission-ready scaffold for the Udacity project.

> **Note:** Udacity provides `classifier.py`, `pet_images/`, and a comprehensive `dognames.txt` in the workspace. This repo includes a compatible `classifier.py` and a *starter* `dognames.txt`. **Before submission**, replace `dognames.txt` with the official file from the classroom to ensure rubric-scoring accuracy.

## How to run

```bash
python check_images.py --dir pet_images/ --arch vgg --dogfile dognames.txt
```

Batch all three models:

```bash
bash run_models_batch.sh
```

### Expected Files
```
check_images.py
classifier.py
get_input_args.py
get_pet_labels.py
classify_images.py
adjust_results4_isadog.py
calculates_results_stats.py
print_results.py
dognames.txt
pet_images/            # images directory
run_models_batch.sh
```

### What this scaffold guarantees (per rubric)
- Timing code at start/end of `check_images.py`
- CLI args: `--dir` (default `pet_images/`), `--arch` (default `vgg`), `--dogfile` (default `dognames.txt`)
- Pet labels parsed from filenames and stored as lowercase, space-separated tokens
- Uses `classifier(images_dir + filename, model)` with `.lower().strip()` normalization
- Results list format: `[label, classifier_output, match(1/0), isdog_label(1/0), isdog_classifier(1/0)]`
- Results stats computed and pretty printed
