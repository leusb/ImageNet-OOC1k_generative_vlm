# TODOs — ImageNet-OOC1k Generative VLMs

## Setup
- [x] Create pilot dataset (25 composites).
- [x] Load LLaVA-1.5-7B on MPS.
- [x] Test standard image inference.
- [x] Set up separate repository.

## Experiment 1 — Semantic Distance

- [x] Validate teacher forcing for object and background labels.
- [x] Extract token logits and log-probabilities.
- [x] Calculate class scores by summing conditional token log-probabilities.
- [x] Implement length-normalized class scoring.
- [x] Evaluate both scoring methods across semantic distance ranks.
- [x] Visualize class preference margins against semantic distance.
- [x] Quantitatively compare summed and length-normalized scoring.
- [x] Prompt robustness: evaluate different semantically equivalent prompt templates and measure score variation.
- [ ] Extend dataset.

## Experiment 2 — Found-but-Lost

### 2.1 Visual Logit Analysis
- [x] Extract vocabulary logits for all 576 visual tokens.
- [x] Extract and visualize individual class-token probabilities.
- [x] Implement summed and length-normalized multi-token class evidence scores.
- [x] Generate and visualize class-level evidence maps.
- [x] Quantify object and background evidence using segmentation masks.
- [x] Evaluate all 25 pilot composites.
- [x] Summarize and visualize regional evidence results.
- [ ] Validate the multi-token aggregation methodology.
- [ ] Compare local evidence with global recognition.
- [ ] Extend evaluation to the full dataset.

### 2.2 Visual Hidden-State Analysis
- [x] Extract visual hidden states across all transformer layers.
- [ ] Analyze representation evolution across layers.
- [ ] Analyze representational similarity between visual patches.
- [ ] Investigate object-background separability using segmentation masks.

### 2.3 Object-Region Teacher Forcing
- [ ] Suppress background visual tokens using segmentation masks.
- [ ] Compare global class scores before and after intervention.
- [ ] Investigate whether object recognition can be recovered.

## Evaluation
- [ ] Generate a larger, distance-stratified dataset.
- [ ] Evaluate additional generative VLMs.
- [ ] Compare results with the original paper.
- [ ] Document the reproducible experimental pipeline.


## Ideas

- [ ] Investigage Cls token of the VIT ?