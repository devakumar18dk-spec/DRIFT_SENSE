\# DRIFT-SENSE Failure Analysis



\## 1. Purpose



Failure analysis is used to understand the situations in which the

current localization approach does not correctly recover the target

position.



The objective is not only to report the error but also to identify

the possible reason for the failure and the corresponding future

improvement.



\## 2. Repetitive-Pattern Ambiguity



One of the main challenges is the highly repetitive nature of

semiconductor structures.



Multiple regions in the search image can have structures that look

similar to the reference image.



A similarity-based system can therefore identify a visually similar

region that is not the actual target.



\### Cause



The local visual appearance of neighboring structures can be almost

identical.



\### Effect



The model may produce a low similarity distance for an incorrect

candidate.



\### Possible Improvement



Use larger contextual regions and combine local similarity with

global structural information.



Hard-negative training can also be used to teach the model to

distinguish between visually similar neighboring structures.



\---



\## 3. Scale-Related Feature Loss



The reference image represents a high-magnification view while the

search image represents a much wider field.



The scale reduction can cause fine structures visible in the

reference image to become very small or disappear in the search

image.



\### Cause



Information is lost when detailed structures are represented at

lower magnification.



\### Effect



The reference and search representations become less visually

similar.



\### Possible Improvement



Use multi-scale feature extraction and scale-aware matching.



\---



\## 4. Blur and Astigmatism



Blur can reduce the visibility of narrow structural features.



Directional blur can also affect different structural orientations

differently.



\### Cause



Imaging conditions can reduce edge sharpness.



\### Effect



Fine features become difficult to compare.



\### Possible Improvement



Train with stronger and more varied blur conditions and use robust

deep features instead of relying primarily on pixel-level similarity.



\---



\## 5. Noise



Noise can alter the appearance of otherwise matching structures.



Relevant noise cases include shot noise and other detector/image

noise.



\### Cause



Pixel intensity variations obscure structural information.



\### Effect



Similarity scores can become less reliable.



\### Possible Improvement



Increase noise diversity during training and use noise-robust

feature extraction.



\---



\## 6. Rotation



Small orientation differences can reduce the similarity between a

reference and its corresponding search region.



\### Cause



The reference and search representations may not have identical

orientation.



\### Effect



The correct candidate may receive a weaker similarity score.



\### Possible Improvement



Use rotation augmentation and evaluate multiple small rotation

hypotheses.



\---



\## 7. Contrast and Gamma Variation



The same structure may have different intensity distributions.



\### Cause



Changes in image contrast or gamma.



\### Effect



Methods that depend strongly on absolute pixel intensity may

consider corresponding regions less similar.



\### Possible Improvement



Use intensity normalization and feature representations that are

less sensitive to absolute brightness.



\---



\## 8. Charging and Streak Artifacts



Charging-related streaks can introduce strong image patterns that

are unrelated to the underlying structure.



\### Cause



Image-acquisition artifacts.



\### Effect



The artifact can interfere with feature matching.



\### Possible Improvement



Include representative artifact patterns during synthetic training

and use artifact-robust feature extraction.



\---



\## 9. Incorrect Candidate Selection



The current prototype can generate several plausible candidates.



Even when the correct structure is present, another candidate may

receive a better similarity score.



The centre-priority rule is useful when multiple candidates are valid,

but it cannot compensate for an incorrect similarity ranking.



\### Possible Improvement



Use a combined ranking function involving:



\- Learned feature similarity

\- Structural similarity

\- Geometric consistency

\- Scale consistency

\- Centre distance



\---



\## 10. Current Experimental Result



The current prototype evaluation produced:



Mean error: 378.31 px



Median error: 384.16 px



Maximum error: 793.23 px



≤ 1 px: 0.00%



≤ 2 px: 0.00%



≤ 4 px: 0.00%



≤ 5 px: 0.00%



≤ 10 px: 0.67%



Mean runtime: 0.2226 seconds



Maximum runtime: 0.3535 seconds



These results indicate that the current prototype is not yet

sufficient for high-precision navigation recovery.



However, the complete pipeline from dataset generation to

localization and quantitative evaluation has been implemented.



\---



\## 11. Main Lessons



The experiments indicate that the main difficulty is not simply

finding a visually similar region.



The key challenge is distinguishing the correct location from

multiple visually similar structures while dealing with scale

reduction and image degradation.



This suggests that future development should focus on:



1\. Multi-scale feature matching

2\. Hard-negative mining

3\. Rotation-aware matching

4\. Better synthetic-to-real image modelling

5\. Global structural context

6\. Improved candidate ranking

7\. Larger and more diverse validation datasets



\---



\## 12. Future Improvement Direction



A stronger future architecture would use:



Reference Image

&#x20;       |

&#x20;       v

Multi-scale Feature Encoder

&#x20;       |

&#x20;       v

Search Image

&#x20;       |

&#x20;       v

Candidate Feature Extraction

&#x20;       |

&#x20;       v

Similarity Matching

&#x20;       |

&#x20;       v

Hard-negative rejection

&#x20;       |

&#x20;       v

Geometric + Centre Re-ranking

&#x20;       |

&#x20;       v

Final Coordinate



This would provide a more robust localization system than relying

on a single similarity score.

