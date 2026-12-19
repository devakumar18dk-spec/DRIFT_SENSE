<div align="center">

<img src="assets/banner.svg" alt="DRIFT-SENSE animated banner" width="100%"/>

# DRIFT-SENSE

### AI-Powered Navigation-Error Recovery for Wafer Inspection

**Applied Materials Hackathon 2026 — SEMICON India**

![Status](https://img.shields.io/badge/status-research%20prototype-orange)
![Python](https://img.shields.io/badge/python-3.x-blue)
![Framework](https://img.shields.io/badge/framework-PyTorch-red)
![Hackathon](https://img.shields.io/badge/Applied%20Materials-Hackathon%202026-4B0082)

</div>

> Click any section title below to expand it.

---

<details open>
<summary><h2>1. Project Overview</h2></summary>

DRIFT-SENSE is a computer-vision and machine-learning based navigation-recovery prototype for semiconductor wafer inspection.

Modern semiconductor wafers contain highly repetitive microscopic structures. During wafer inspection, the inspection stage may need to return to a previously inspected location. Mechanical stage drift, vibration, thermal effects, and other acquisition variations can cause the inspection system to land at a slightly different position.

DRIFT-SENSE addresses this problem as an image-localization task.

The system receives:

1. A high-magnification reference image representing a previously inspected region.
2. A lower-magnification search image representing a wider field of view.

The objective is to locate the structure represented by the reference image inside the search image and return its position in search-image coordinates.

The problem statement specifies a nominal 100× reference image and a 10× search image, giving an approximately 10:1 magnification relationship.

The solution is designed around the following principle:

> Find the structure corresponding to the previously inspected reference region in the wider search field and recover its navigation position automatically.

</details>

<details>
<summary><h2>2. Problem Understanding</h2></summary>

<div align="center">
<img src="assets/flow.svg" alt="Navigation recovery flow" width="95%"/>
</div>

### 2.1 Navigation-Error Context

Semiconductor inspection involves repeated movement between locations on a wafer. Because the wafer contains many repeated structures, the inspection tool must distinguish the intended structure from visually similar neighboring structures.

A small positioning error can result from:

- Stage drift
- Mechanical vibration
- Thermal effects
- Small positioning or jitter errors
- Imaging variations
- Scale variation
- Small rotation
- SEM image degradation

The challenge is therefore not simply object detection.

It is a **visual re-localization problem**:

```text
Previously inspected location
          |
          v
     100× Reference
          |
          v
     Search inside
     wider 10× field
          |
          v
Find corresponding structure
          |
          v
Return navigation coordinates
```

The official problem statement describes the task as locating the same structure from a high-magnification reference image inside a wider lower-magnification search image. If multiple valid matches exist, the valid match closest to the centre of the search image must be selected.

</details>

<details>
<summary><h2>3. Input and Output Definition</h2></summary>

### 3.1 Reference Image

The reference image represents:

- A 100× magnification close-up
- A previously inspected region
- A high-resolution view of the target structure
- A 1000 × 1000 grayscale image

The reference image provides the visual information that must be recovered in the wider search field.

### 3.2 Search Image

The search image represents:

- A 10× magnification field
- A wider physical area
- A lower-magnification representation
- A 1000 × 1000 grayscale image

The same target structure appears at approximately 10× reduced scale in the search image.

### 3.3 Output

The system returns:

```text
(x, y)
```

where:

- `(0, 0)` is the top-left corner of the search image
- `x` increases from left to right
- `y` increases from top to bottom

The predicted coordinates represent the recovered target location in search-image pixels.

</details>

<details>
<summary><h2>4. Multiple-Match Decision Rule</h2></summary>

<div align="center">
<img src="assets/decision.svg" alt="Multiple-match decision rule" width="95%"/>
</div>

Wafer structures are highly repetitive.

Therefore, several regions may appear visually similar to the reference.

DRIFT-SENSE follows the required center-priority decision rule:

```text
Candidate 1 ── similarity score ──┐
Candidate 2 ── similarity score ──┤
Candidate 3 ── similarity score ──┤
Candidate N ── similarity score ──┘
                                  |
                                  v
                         Valid candidate set
                                  |
                                  v
                     Distance from image centre
                                  |
                                  v
                         Selected candidate
```

If multiple candidates are considered valid matches, the candidate whose centre is closest to the centre of the search image is selected.

This is particularly important for repetitive wafer structures, where visual similarity alone can produce multiple plausible locations.

</details>

<details>
<summary><h2>5. Semiconductor Structure Used</h2></summary>

The synthetic dataset uses a **DRAM-style repeated microscopic structure**.

The generated images represent a simplified structural model rather than confidential semiconductor-fabrication data.

The structure is designed to contain:

- Repeated cell-like regions
- Variable local pattern pitch
- Different structural densities
- Process-field boundaries
- Small geometric variations
- SEM-like grayscale appearance

The purpose is not to reproduce a proprietary fabrication process, but to create a controllable synthetic environment in which the navigation-recovery problem can be evaluated.

The participant document explicitly permits either DRAM-style or FinFET-style structures and requires the use of public structural knowledge and participant-created synthetic data rather than confidential fab data.

</details>

<details>
<summary><h2>6. Synthetic Dataset Generation</h2></summary>

<div align="center">
<img src="assets/dataset.svg" alt="Generated sample contents" width="95%"/>
</div>

The dataset generator creates paired images consisting of:

```text
Reference Image
       +
Search Image
       +
Ground Truth
       +
Generation Metadata
```

Each generated pair contains a known target location.

The generation process is parameterized using a random seed so that the dataset can be reproduced.

Each metadata record stores information such as:

- Pair ID
- Architecture
- Search image path
- Reference image path
- Image dimensions
- Magnification
- Scale relationship
- Rotation
- Ground-truth coordinates
- Ground-truth bounding box
- Noise/degradation parameters
- Generation seed

Example:

```json
{
  "pair_id": "000000",
  "reference_image": "reference/reference_000000.png",
  "search_image": "search/search_000000.png",
  "reference_size_px": [1000, 1000],
  "search_size_px": [1000, 1000],
  "reference_magnification": 100,
  "search_magnification": 10,
  "magnification_ratio": 10,
  "ground_truth_box": [103, 263, 100, 100]
}
```

This metadata makes the synthetic experiment reproducible and provides the ground truth required for evaluation.

</details>

<details>
<summary><h2>7. Synthetic Image Model</h2></summary>

The generated search field is constructed from repeated process-field structures.

Different regions can have different structural pitches and orientations.

This is important because a perfectly uniform grid would make the localization problem unrealistically easy.

The generator therefore introduces variation between fields.

The current synthetic model uses a repeated-field structure with varying continuous grid pitch.

The target is selected from a valid process-field region rather than from a broad boundary/street region.

The reference is generated from the target region using the intended magnification relationship.

</details>

<details>
<summary><h2>8. SEM-Style Image Degradation</h2></summary>

<div align="center">
<img src="assets/degradation.svg" alt="SEM-style degradation effects" width="95%"/>
</div>

Real inspection images are not ideal digital drawings.

The problem statement specifically identifies several possible degradation mechanisms.

DRIFT-SENSE models these conditions at different levels to make the synthetic data more representative of inspection imagery.

### 8.1 Noise

Possible noise mechanisms include:

- Shot noise
- Detector noise
- SEM-like grain
- Speckle
- Salt-and-pepper noise

Noise changes the intensity of pixels while preserving the overall structural information.

### 8.2 Blur and Spot-Size Effects

Finite beam spot size and imaging conditions can soften structural boundaries.

The synthetic pipeline therefore allows controlled blur.

Two important effects are:

```text
Sharp structure
      ↓
Beam / imaging response
      ↓
Slightly softened structure
```

and, at stronger degradation:

```text
Fine structure
      ↓
Blur
      ↓
Loss of narrow features
```

### 8.3 Astigmatism

Astigmatism can produce direction-dependent image sharpness.

Instead of all directions being equally sharp, one structural direction may appear slightly more blurred than another.

This is important for repeated semiconductor patterns because directional features can become harder to compare.

### 8.4 Contrast and Gamma Variation

SEM images can exhibit differences in intensity response.

The generator therefore allows controlled gamma and contrast variation.

This tests whether the localization method depends too strongly on absolute pixel intensity.

### 8.5 Charging Streaks

Charging can produce bright or dark streak-like artifacts.

A simplified synthetic model can introduce localized streak disturbances.

Conceptually:

```text
Normal SEM field
       ↓
Charging effect
       ↓
Localized intensity streak
       ↓
Possible feature confusion
```

### 8.6 Drift and Jitter

Mechanical or acquisition drift can shift image content.

Small jitter is introduced to represent imperfect positioning.

This is particularly relevant because the overall challenge is specifically concerned with navigation recovery after positioning errors.

### 8.7 Downsampling / Feature Loss

The search image represents a much wider field than the reference image.

Consequently, fine structures visible at high magnification may become extremely small at the lower magnification.

This can lead to:

- Feature merging
- Feature disappearance
- Reduced edge definition
- Loss of fine detail
- Ambiguous repeated patterns

This is one of the most important difficulties in the problem.

</details>

<details>
<summary><h2>9. Scale Relationship</h2></summary>

<div align="center">
<img src="assets/scale.svg" alt="Scale relationship 100x vs 10x" width="95%"/>
</div>

The nominal relationship is:

```text
Reference = 100×
Search    = 10×
Ratio     = 10:1
```

Therefore, a structure occupying approximately:

```text
1000 × 1000 pixels
```

in the reference representation is represented at approximately:

```text
100 × 100 pixels
```

in the search image.

The localization algorithm must explicitly account for this scale difference.

It must not depend on an accidental same-scale template match.

The challenge documentation also identifies approximately 9:1 to 11:1 as a useful robustness range.

</details>

<details>
<summary><h2>10. Rotation Robustness</h2></summary>

<div align="center">
<img src="assets/rotation.svg" alt="Small rotation robustness" width="95%"/>
</div>

Small orientation differences may occur between the reference and search images.

The challenge specifies approximately:

```text
±1° to ±2°
```

of rotation variation.

Therefore, a practical localization system should not assume perfect rotational alignment.

The synthetic generator can introduce small rotations during data generation.

</details>

<details>
<summary><h2>11. Localization Architecture</h2></summary>

<div align="center">
<img src="assets/siamese.svg" alt="Siamese CNN architecture" width="95%"/>
</div>

The project explores both classical computer vision and machine-learning approaches.

The development process used a Siamese-style CNN architecture for learning visual similarity between image regions.

The architecture contains:

```text
Input image
    |
    v
Conv2D 32
    |
BatchNorm
    |
ReLU
    |
MaxPool
    |
Conv2D 64
    |
BatchNorm
    |
ReLU
    |
MaxPool
    |
Conv2D 128
    |
BatchNorm
    |
ReLU
    |
MaxPool
    |
Conv2D 128
    |
BatchNorm
    |
ReLU
    |
Global Average Pooling
    |
Linear Layer
    |
64-dimensional embedding
```

The two images are represented in the same embedding space.

The distance between embeddings provides a measure of visual similarity.

Conceptually:

```text
Reference ──► CNN Encoder ──► Embedding A
                                  |
                                  | distance
                                  |
Search crop ─► CNN Encoder ──► Embedding B
                                  |
                                  v
                           Similarity score
```

A lower embedding distance represents a more similar candidate under the trained model.

</details>

<details>
<summary><h2>12. Candidate Search</h2></summary>

The wider search image cannot be treated as a single object.

Instead, the search field is examined through candidate regions.

For each candidate:

```text
Search region
      ↓
Preprocessing
      ↓
Feature representation
      ↓
Similarity comparison
      ↓
Candidate score
```

The highest-quality candidates are retained.

Because the wafer contains repeated structures, the system does not blindly accept the first visual match.

Candidate ranking is combined with the required centre-priority rule.

</details>

<details>
<summary><h2>13. Center-Priority Selection</h2></summary>

<div align="center">
<img src="assets/center_priority.svg" alt="Center-priority selection" width="95%"/>
</div>

The centre of a 1000 × 1000 search image is:

```text
(500, 500)
```

For every candidate region:

```text
candidate centre = (cx, cy)
```

the centre distance is calculated as:

```text
d = sqrt(
        (cx - 500)^2 +
        (cy - 500)^2
    )
```

When multiple candidates satisfy the matching criterion, the candidate with the smallest centre distance is preferred.

This addresses repeated-pattern ambiguity.

</details>

<details>
<summary><h2>14. Current Prototype Implementation</h2></summary>

<div align="center">
<img src="assets/code_pipeline.svg" alt="Prototype pipeline" width="95%"/>
</div>

The current implementation contains:

```text
generate_dataset.py
        |
        v
Synthetic reference/search pairs
        |
        v
localize.py
        |
        v
Candidate localization
        |
        v
predictions.csv
        |
        v
evaluate.py
        |
        v
metrics.txt + visualizations
```

The implementation is designed to operate on a batch of image pairs without requiring manual source-code changes for each pair.

</details>

<details>
<summary><h2>15. Dataset Organization</h2></summary>

The dataset follows the structure:

```text
dataset/
│
├── reference/
│   ├── reference_000000.png
│   ├── reference_000001.png
│   └── ...
│
├── search/
│   ├── search_000000.png
│   ├── search_000001.png
│   └── ...
│
├── metadata/
│   ├── metadata_000000.json
│   ├── metadata_000001.json
│   └── ...
│
└── manifest.jsonl
```

Each reference image corresponds to a search image using the same pair ID.

Example:

```text
reference_000025.png
        ↕
search_000025.png
        ↕
metadata_000025.json
```

</details>

<details>
<summary><h2>16. Output Organization</h2></summary>

The localization results are stored as:

```text
submission/
│
├── README.md
├── requirements.txt
├── generate_dataset.py
├── localize.py
│
└── results/
    ├── predictions.csv
    ├── metrics.txt
    │
    └── visualizations/
        ├── 000000.png
        ├── 000001.png
        └── ...
```

</details>

<details>
<summary><h2>17. Prediction CSV</h2></summary>

The prediction file contains the predicted location for each pair.

Typical fields include:

```text
pair_id
predicted_x
predicted_y
predicted_width
predicted_height
match_score
center_distance
runtime_sec
```

The coordinates are reported in search-image pixels.

</details>

<details>
<summary><h2>18. Evaluation Method</h2></summary>

The official participant document specifies Euclidean localization error:

```text
error =
sqrt(
    (xpred - xtrue)^2 +
    (ypred - ytrue)^2
)
```

The validation should report:

- 1-pixel pass rate
- 2-pixel pass rate
- 4-pixel pass rate
- 5-pixel pass rate
- Mean error
- Median error
- Worst-case error
- Runtime per image pair

The challenge also recommends testing different:

- Noise levels
- Target positions
- Scale ratios
- Rotation values

and documenting at least one genuine failure case.

</details>

<details open>
<summary><h2>19. Current Experimental Result</h2></summary>

<div align="center">
<img src="assets/results.svg" alt="Current experimental result" width="95%"/>
</div>

The current prototype was executed on:

```text
Evaluated pairs: 149
```

Current measured result:

| Metric | Value |
|---|---|
| Mean error | 378.31 px |
| Median error | 384.16 px |
| Maximum error | 793.23 px |
| ≤ 1 px pass rate | 0.00% |
| ≤ 2 px pass rate | 0.00% |
| ≤ 4 px pass rate | 0.00% |
| ≤ 5 px pass rate | 0.00% |
| ≤ 10 px pass rate | 0.67% |
| Mean runtime | 0.2226 sec |
| Maximum runtime | 0.3535 sec |

These results are reported transparently and should not be interpreted as final production-level localization accuracy.

The current implementation demonstrates the complete localization and evaluation pipeline, while the accuracy remains an area for improvement.

</details>

<details>
<summary><h2>20. Failure Analysis</h2></summary>

<div align="center">
<img src="assets/failure.svg" alt="Repeated-pattern ambiguity failure case" width="95%"/>
</div>

### Failure Case: Repeated-Pattern Ambiguity

One major failure mode occurs when multiple areas of the search image contain visually similar repeated structures.

For example:

```text
             Search Image
     ┌───────────┬───────────┐
     │ pattern A │ pattern B │
     │           │           │
     ├───────────┼───────────┤
     │ pattern C │ pattern D │
     │           │           │
     └───────────┴───────────┘
             ↑
      multiple candidates
```

A similarity-based method may identify a visually similar region that is not the true target.

This is particularly challenging because semiconductor structures are intentionally repetitive.

The failure is therefore not necessarily caused by the absence of a matching structure. It can be caused by **multiple structurally similar candidates**.

</details>

<details>
<summary><h2>21. Other Important Failure Cases</h2></summary>

### 21.1 Excessive Noise

High detector or shot noise can reduce the similarity between the reference and the corresponding search region.

Effect:

```text
Reference
   ↓
Clear features

Search
   ↓
Noise + reduced contrast
   ↓
Lower feature similarity
```

### 21.2 Blur / Astigmatism

If the search structure becomes too blurred, narrow lines may merge.

This can transform:

```text
| | | | | |
```

into something closer to:

```text
|||||||
```

and reduce localization confidence.

### 21.3 Feature Loss Due to Scale Reduction

The 10:1 magnification difference is itself a difficult transformation.

Fine features visible in the 100× reference may occupy only a few pixels in the 10× search image.

Some information is therefore irreversibly lost.

### 21.4 Small Rotation

A reference structure rotated by even a small amount may not align perfectly with the corresponding search structure.

This can reduce direct pixel similarity.

### 21.5 Contrast / Gamma Variation

The same physical structure may appear with different brightness distributions.

A method that depends too strongly on raw intensity may therefore fail even when the geometry is correct.

### 21.6 Position Near Repetitive Structures

A target surrounded by visually identical structures can create several plausible matches.

This is the reason the center-priority rule is an important part of the final decision process.

</details>

<details>
<summary><h2>22. Robustness Strategy</h2></summary>

<div align="center">
<img src="assets/robustness.svg" alt="Progressive robustness testing" width="95%"/>
</div>

A robust implementation should progressively test:

**Normal Case**

```text
10:1 scale
low noise
low blur
small/no rotation
```

**Moderate Case**

```text
9:1–11:1 scale
moderate noise
moderate blur
±1° rotation
```

**Difficult Case**

```text
9:1–11:1 scale
higher noise
stronger blur
±2° rotation
repeated patterns
target away from centre
```

The goal is to understand not only whether the model works, but **why and when it fails**.

</details>

<details>
<summary><h2>23. Why Machine Learning Was Considered</h2></summary>

The challenge explicitly allows:

- Classical computer vision
- Machine learning
- Deep learning
- Hybrid approaches

Deep learning is not mandatory.

A Siamese architecture was selected for experimentation because the problem is fundamentally based on comparing two views of the same microscopic structure.

Instead of directly classifying an image, a Siamese model learns a representation in which visually corresponding regions should have smaller feature distances.

This is conceptually suitable for reference-to-search localization.

</details>

<details>
<summary><h2>24. Training Dataset</h2></summary>

The ML dataset was constructed from image pairs derived from the synthetic dataset.

The training split used:

| Split | Total | Positive | Negative |
|---|---|---|---|
| Train | 3200 | 800 | 2400 |
| Validation | 400 | 100 | 300 |
| Test | 400 | 100 | 300 |

</details>

<details>
<summary><h2>25. ML Training Result</h2></summary>

The Siamese CNN was trained using GPU acceleration.

Hardware:

| Component | Detail |
|---|---|
| GPU | NVIDIA Tesla T4 |
| CUDA | Available |
| PyTorch | 2.11.0+cu128 |

The best validation result during the recorded experiment was approximately:

```text
Validation accuracy: 74.75%
```

This demonstrates that the model learned useful visual similarity information, but the classification accuracy should not be confused with final pixel-level localization accuracy.

Further optimization is required to convert the learned similarity into reliable sub-region localization.

</details>

<details>
<summary><h2>26. Runtime Considerations</h2></summary>

The current localization prototype was measured at approximately:

```text
Mean runtime: 0.2226 seconds / pair
Maximum runtime: 0.3535 seconds / pair
```

Runtime depends on:

- Image resolution
- Number of candidate regions
- Number of scales
- Number of candidate comparisons
- CPU/GPU availability

The solution therefore attempts to balance localization quality and computational cost.

</details>

<details>
<summary><h2>27. Reproducibility</h2></summary>

Synthetic data generation uses explicit random seeds.

Example:

```bash
python generate_dataset.py \
    --output dataset \
    --count 1000 \
    --seed 42
```

The seed is stored in the metadata for each generated pair.

This allows experiments to be repeated.

</details>

<details>
<summary><h2>28. Environment Setup</h2></summary>

Recommended environment:

```text
Python 3.x
PyTorch
OpenCV
NumPy
Pillow
```

Install dependencies:

```bash
pip install -r requirements.txt
```

</details>

<details>
<summary><h2>29. Dataset Generation</h2></summary>

Run:

```bash
python generate_dataset.py \
    --output dataset \
    --count 1000 \
    --seed 42
```

The generator creates:

```text
dataset/
├── reference/
├── search/
├── metadata/
└── manifest.jsonl
```

</details>

<details>
<summary><h2>30. Localization</h2></summary>

Run:

```bash
python localize.py
```

The program processes the image pairs and produces:

```text
submission/results/predictions.csv
```

and visualization images.

</details>

<details>
<summary><h2>31. Evaluation</h2></summary>

Run:

```bash
python evaluate.py
```

The evaluation script calculates:

```text
Mean error
Median error
Worst-case error
1-pixel pass rate
2-pixel pass rate
4-pixel pass rate
5-pixel pass rate
10-pixel diagnostic pass rate
Runtime
```

</details>

<details>
<summary><h2>32. Coordinate Convention</h2></summary>

<div align="center">
<img src="assets/coordinates.svg" alt="Coordinate convention" width="95%"/>
</div>

All coordinates use the following convention:

```text
(0,0)
  ┌──────────────────────────────► X
  │
  │
  │
  │
  │
  ▼
  Y
```

Therefore:

```text
Origin = top-left
x → right
y → down
```

Ground-truth and predicted coordinates must use the same convention.

</details>

<details>
<summary><h2>33. Assumptions</h2></summary>

The current implementation assumes:

1. Input images are grayscale.
2. Reference and search images are 1000 × 1000 pixels.
3. The reference corresponds approximately to a 100× view.
4. The search image corresponds approximately to a 10× view.
5. The target exists somewhere in the search field.
6. The target is represented by a 100×100-pixel region in the current synthetic setup.
7. Small scale and rotation variations may occur.
8. Multiple visually similar candidates may exist.
9. The closest valid candidate to the search-image centre should be selected.
10. Ground-truth metadata is available during synthetic-data evaluation.

</details>

<details>
<summary><h2>34. Project Limitations</h2></summary>

The current implementation is a prototype.

The main limitations are:

**1. Synthetic-to-real gap**

Synthetic images cannot reproduce every physical SEM imaging condition.

Real semiconductor inspection images may contain additional process-specific structures and acquisition artifacts.

**2. Repetitive structures**

Repeated wafer patterns can create multiple visually similar candidates.

**3. Scale information loss**

The 10× search image contains less fine structural information than the 100× reference.

**4. Limited validation data**

The current documented experiment uses a subset of the generated dataset.

**5. Localization accuracy**

The current measured localization error indicates that the prototype requires additional algorithmic improvement before it can be considered production-ready.

</details>

<details>
<summary><h2>35. Future Improvements</h2></summary>

Several improvements can significantly strengthen the system:

**Multi-scale deep feature matching**

Instead of relying primarily on pixel-level similarity, use feature maps from multiple CNN layers.

**Hard-negative mining**

Train specifically on difficult candidates that look similar to the target.

**Rotation-aware matching**

Generate and evaluate multiple small rotations.

**Scale-aware search**

Explicitly evaluate the 9:1–11:1 scale range.

**Feature pyramids**

Use multiple resolutions to preserve both large structural context and fine details.

**Candidate re-ranking**

Combine:

```text
CNN similarity
+
structural similarity
+
geometric consistency
+
centre distance
```

instead of relying on a single score.

**Real-data validation**

After synthetic validation, evaluate the method using representative real SEM inspection images when permitted.

</details>

<details>
<summary><h2>36. Failure-Analysis Philosophy</h2></summary>

A failure is treated as useful information rather than hidden from the evaluation.

For every major failure, the following questions should be considered:

1. Did the target structure disappear during scale reduction?
2. Was the image too noisy?
3. Was the structure blurred?
4. Was there a rotation mismatch?
5. Was the candidate visually similar to another repeated structure?
6. Was the correct candidate generated but incorrectly ranked?
7. Did the centre-priority rule select the wrong candidate?
8. Did the synthetic image differ too much from the expected SEM appearance?

This provides a clear path from evaluation results to future algorithm improvements.

</details>

<details>
<summary><h2>37. Expected Final Submission Structure</h2></summary>

The recommended submission structure is:

```text
submission/
│
├── solution_presentation.pptx
│
├── README.md
│
├── requirements.txt
│
├── generate_dataset.py
│
├── localize.py
│
├── configs/
│
├── src/
│
├── model/
│
├── results/
│   ├── predictions.csv
│   ├── metrics.txt
│   └── visualizations/
│
└── references/
```

The official participant document specifically recommends this organization for the solution submission.

</details>

<details>
<summary><h2>38. Deliverables</h2></summary>

The project deliverables are:

**1. Solution Presentation**

The presentation should explain:

- Problem understanding
- Navigation-error context
- End-to-end approach
- DRAM/FinFET synthetic-data design
- Noise and degradation modelling
- Localization method
- Experiments
- Runtime
- Failure analysis
- Limitations
- Future work

**2. Source Code**

Separate Python implementations should be provided for:

```text
Dataset generation
Localization / inference
```

**3. README**

This document provides:

- Environment setup
- Folder structure
- Commands
- Input/output definitions
- Coordinate convention
- Assumptions
- Methodology
- Evaluation
- Failure analysis

**4. Dependencies**

Provided through:

```text
requirements.txt
```

**5. Results**

Provided through:

```text
predictions.csv
metrics.txt
visualizations/
```

**6. Manifest / Metadata**

The dataset metadata provides:

- Reference path
- Search path
- Ground truth
- Generation parameters
- Random seed
- Transformation parameters

**7. References**

Public references supporting:

- Semiconductor structures
- SEM imaging
- Image degradation
- Noise modelling
- Synthetic-data assumptions

should be included with the final submission.

</details>

<details open>
<summary><h2>39. Key Takeaway</h2></summary>

DRIFT-SENSE treats wafer navigation recovery as a visual correspondence problem.

The core challenge is:

```text
High-magnification reference
             ↓
      Scale difference
             ↓
Wider low-magnification field
             ↓
      Repeated structures
             ↓
       Multiple matches
             ↓
 Similarity + centre priority
             ↓
      Navigation position
```

The project demonstrates a complete reproducible pipeline for:

```text
Synthetic data generation
        ↓
Image-pair preparation
        ↓
Similarity-based localization
        ↓
Candidate selection
        ↓
Coordinate prediction
        ↓
Quantitative evaluation
        ↓
Failure analysis
```

The current implementation is a research prototype rather than a production inspection system. Its current accuracy limitations are documented explicitly so that subsequent improvements can be measured objectively.

</details>

<details>
<summary><h2>40. References and Problem-Statement Basis</h2></summary>

The project requirements, coordinate convention, 100×/10× imaging relationship, centre-priority rule, synthetic-data requirements, degradation cases, validation metrics and submission requirements are based on the official:

**Applied Materials – Drift-Sense: AI-Powered Navigation-Error Recovery for Wafer Inspection Tools – Participant Help Document, Hackathon 2026 / SEMICON India.**

The problem statement specifies the use of 1000 × 1000 grayscale reference and search images, a nominal 10:1 magnification relationship, small rotation variation, centre-priority selection for multiple matches, and quantitative localization evaluation.

Public technical references supporting semiconductor structures, SEM image formation and image-degradation modelling should be added to the `references/` directory and cited in the presentation and final documentation.

</details>

---

<div align="center">

*DRIFT-SENSE — Applied Materials Hackathon 2026 / SEMICON India*

</div>
