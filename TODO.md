# TODOs — ImageNet-OOC1k Generative VLMs

## Setup
- [x] Create pilot dataset (25 composites).
- [x] Load LLaVA-1.5-7B on MPS.
- [x] Test standard image inference.
- [x] Set up separate repository.

## Experiment 1 — Semantic Distance
- [x] Validate teacher forcing for object and background labels.
- [ ] Issue: How do we account for robust prompts/ given class labels?
- [x] Extract token logits and log-probabilities.
- [x] Calculate class scores by summing token log-probabilities
- [x] Evaluate across semantic distance ranks.
- [ ] Visualize recognition confidence against semantic distance.
- [ ] Extend dataset

## Experiment 2 — Found-but-Lost

### 2.1 Patch-wise Representation Analysis
- [ ] Extract the vocabulary logits for all 576 visual tokens.
- [ ] Extract and sum class-token log-probabilities for each patch.
- [ ] Generate spatial heatmaps (24 × 24 patches).
- [ ] Compare patch-level evidence with the overall prediction.

### 2.2 Object-region Teacher Forcing
- [ ] Map the object segmentation mask to the visual-token grid.
- [ ] Compute class scores using all visual tokens.
- [ ] Compute class scores using only object-region tokens.
- [ ] Investigate whether suppressing background tokens
      recovers object recognition.

## Evaluation
- [ ] Generate a larger, distance-stratified dataset.
- [ ] Evaluate additional generative VLMs.
- [ ] Compare results with the original paper.
- [ ] Document the reproducible experimental pipeline.