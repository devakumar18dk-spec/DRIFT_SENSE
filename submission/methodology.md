\# DRIFT-SENSE Methodology



\## 1. Problem Formulation



The problem is formulated as an image-to-image localization task.

A high-magnification reference image is used to locate the

corresponding structure inside a wider, lower-magnification search

image.



\## 2. Input Images



The reference image represents the previously inspected region,

while the search image represents the wider field in which the

corresponding structure must be recovered.



The nominal magnification relationship is:



100× reference

10× search



giving an approximately 10:1 scale relationship.



\## 3. Synthetic Dataset Generation



Because the project uses synthetic data, paired reference and search

images are generated with known ground-truth coordinates.



Each pair contains:



\- Reference image

\- Search image

\- Ground-truth location

\- Metadata



The metadata records the parameters used to generate each sample.



\## 4. Image Variation



The synthetic dataset introduces controlled variation to make the

localization problem less trivial.



The considered variations include:



\- Structural pitch variation

\- Position variation

\- Noise

\- Blur

\- Contrast/gamma variation

\- Small rotation

\- Imaging-related degradation



\## 5. Candidate Generation



The search image is divided into candidate regions.



Each candidate is compared against the reference representation.



The objective is to determine which candidate most closely

corresponds to the reference structure.



\## 6. Siamese CNN Approach



A Siamese-style convolutional neural network was explored for

learning visual similarity.



The network converts the reference and candidate images into

feature embeddings.



The distance between the embeddings is used as a similarity measure.



\## 7. Candidate Ranking



Candidate regions are ranked according to their similarity score.



Because wafer structures are repetitive, several candidates may have

similar visual scores.



Therefore, similarity is combined with the required centre-priority

selection strategy.



\## 8. Centre-Priority Selection



For a 1000 × 1000 search image, the image centre is:



(500, 500)



The distance of each candidate from the image centre is calculated.



When multiple candidates are considered valid matches, the candidate

closest to the search-image centre is preferred.



\## 9. Coordinate System



Coordinates use the top-left corner as the origin.



X increases from left to right.



Y increases from top to bottom.



\## 10. Evaluation



Localization error is calculated using Euclidean distance between the

predicted and ground-truth coordinates.



The evaluation reports:



\- Mean error

\- Median error

\- Maximum error

\- 1-pixel accuracy

\- 2-pixel accuracy

\- 4-pixel accuracy

\- 5-pixel accuracy

\- Runtime



\## 11. Current Prototype



The current prototype demonstrates the complete workflow from

synthetic-data generation through localization and evaluation.



The current result is treated as a prototype baseline rather than a

production-ready inspection solution.

