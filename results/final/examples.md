# Real examples from the final runs

Copied verbatim from `results/final/<run>/exam_*.json`, `trace_*.json` and `scores.json`.

## 1. The critic removes two give-aways (longest option, words from the stem)

System: **multi-agent + IWF critic** · run `final1` · id `ff334be9` · topic: 2D Transformations & Line Equations · Bloom: analyze

**Attempt 1** (revision 0) — judge mean 5.0, sent back; options the judge found correct: C (marked C); rule-based flaws: longest_option_correct, word_repeat, convergence; critic fired

> If a transformation is applied to a set of parallel lines such that they no longer remain parallel and instead intersect at a specific vanishing point, which of the following best describes the nature of this transformation?
>
> A. It is an affine transformation because it is not angle-preserving.
> B. It is a similarity transformation due to the presence of scaling parameters.
> C. It is a projective transformation because it contains the three specific parameters that allow parallel lines to intersect. ✔
> D. It is a rigid body transformation because it preserves the distance between points.

Feedback: Item-writing flaws to fix (keep the same correct answer and evidence):
- The correct option is much longer than the others; shorten it or make the distractors equally detailed so length does not give the answer away.
- The word(s) intersect, lines, parallel, specific appear in the stem and only in the correct option, which gives the answer away; rephrase the correct option or use them in distractors too.

**Attempt 2** (revision 1) — judge mean 5.0, sent back; options the judge found correct: C (marked C); rule-based flaws: word_repeat, convergence; critic fired

> If a transformation is applied to a set of parallel lines such that they no longer remain parallel and instead intersect at a specific vanishing point, which of the following best describes the nature of this transformation?
>
> A. It is an affine transformation because it is not angle-preserving.
> B. It is a similarity transformation due to the presence of scaling parameters.
> C. It is a projective transformation because of its three specific parameters. ✔
> D. It is a rigid body transformation because it preserves the distance between points.

Feedback: Item-writing flaws to fix (keep the same correct answer and evidence):
- The word(s) specific appear in the stem and only in the correct option, which gives the answer away; rephrase the correct option or use them in distractors too.

**Attempt 3** (revision 2) — judge mean 5.0, passed; options the judge found correct: C (marked C); rule-based flaws: convergence

> If a transformation is applied to a set of parallel lines such that they no longer remain parallel and instead intersect at a vanishing point, which of the following best describes the nature of this transformation?
>
> A. It is an affine transformation because it is not angle-preserving.
> B. It is a similarity transformation due to the presence of scaling parameters.
> C. It is a projective transformation because of its three additional parameters. ✔
> D. It is a rigid body transformation because it preserves the distance between points.

Feedback: none

Final marked answer: **C**. Explanation: A projective transformation is characterized by the fact that parallel lines may not stay parallel; this behavior is caused by the 3 parameters that constitute the 'projective part' of the transformation (2- Homogeneous Coordinates, p.31). An affine transformation preserves parallelism even if it is not angle-preserving (2- Homogeneous Coordinates, p.30). A similarity transformation includes scaling but still maintains properties like angle preservation or parallel line preservation depending on context, but specifically, it is the projective part that leads to the loss of parallelism (2- Homogeneous Coordinates, p.30, p.31). A rigid body transformation only involves translation and rotation, which does not account for the convergence of parallel lines at a vanishing point (2- Homogeneous Coordinates, p.29).

Frozen evaluator (Qwen): mean 4.6, grounded 5, correct_answer 5, clarity 4, distractor_quality 4, bloom_match 5, passed. Rule-based flaws of the final version: convergence.

## 2. The critic removes a clang clue: 'row' in the stem, 'row vector' in the answer

System: **multi-agent + IWF critic** · run `final1` · id `a1823923` · topic: Jacobian Matrices & Differential Motion · Bloom: apply

**Attempt 1** (revision 0) — judge mean 4.8, sent back; options the judge found correct: B (marked B); rule-based flaws: word_repeat; critic fired

> A robotic manipulator has its end effector position defined by the functions $x = f_1(q_1, \text{...}, q_n)$ and $y = f_2(q_1, \text{...}, q_n)$. If you are calculating the differential change in the vertical position $\delta y$ using a Jacobian matrix approach, which of the following correctly represents the structure of the row in the Jacobian matrix corresponding to the $y$ component?
>
> A. A column vector containing the partial derivatives $\frac{\partial y}{\partial q_1}, \dots, \frac{\partial y}{\partial q_n}$
> B. A row vector containing the partial derivatives $\frac{\partial y}{\partial q_1}, \dots, \frac{\partial y}{\partial q_n}$ ✔
> C. A scalar value representing the sum of all partial derivatives $\sum \frac{\partial y}{\partial q_i}$
> D. A single derivative component $\frac{\partial y}{\partial q_i}$ for a specific joint $i$

Feedback: Item-writing flaws to fix (keep the same correct answer and evidence):
- The word(s) row appear in the stem and only in the correct option, which gives the answer away; rephrase the correct option or use them in distractors too.

**Attempt 2** (revision 1) — judge mean 4.8, passed; options the judge found correct: B (marked B); rule-based flaws: none

> A robotic manipulator has its end effector position defined by the functions $x = f_1(q_1, \text{...}, q_n)$ and $y = f_2(q_1, \text{...}, q_n)$. If you are calculating the differential change in the vertical position $\delta y$ using a Jacobian matrix approach, which of the following correctly represents the structure of the partial derivatives for the $y$ component?
>
> A. A column vector containing the partial derivatives $\frac{\partial y}{\partial q_1}, \dots, \frac{\partial y}{\partial q_n}$
> B. A row vector containing the partial derivatives $\frac{\partial y}{\partial q_1}, \dots, \frac{\partial y}{\partial q_n}$ ✔
> C. A scalar value representing the sum of all partial derivatives $\sum \frac{\partial y}{\partial q_i}$
> D. A single derivative component $\frac{\partial y}{\partial q_i}$ for a specific joint $i$

Feedback: none

Final marked answer: **B**. Explanation: The Jacobian matrix relates variations in generalized coordinates $\delta q$ to variations in the output vector $\delta x$. For any component of the output (such as $y$), the corresponding row in the Jacobian matrix is a row vector composed of the partial derivatives of that component with respect to each generalized coordinate: $J_v = [\frac{\partial x_P}{\partial q_1} \dots \frac{\partial x_P}{\partial q_n}]$ (Lecture-Slides (1), p.234). Therefore, the entry for $\delta y$ is a row vector of its partial derivatives with respect to all $q_i$. The other options are incorrect because the Jacobian component for a single output dimension is not a column vector (which would imply a different dimensionality for $\delta x$), not a simple sum, and not limited to just one specific joint.

Frozen evaluator (Qwen): mean 4.6, grounded 5, correct_answer 5, clarity 4, distractor_quality 4, bloom_match 5, passed. Rule-based flaws of the final version: none.

## 3. The critic's fix creates a second correct answer; the judge catches it

System: **multi-agent + IWF critic** · run `final1` · id `c4b64e00` · topic: Camera Calibration & Mapping · Bloom: understand

**Attempt 1** (revision 0) — judge mean 5.0, sent back; options the judge found correct: B (marked B); rule-based flaws: absolute_terms; critic fired

> In the context of camera calibration matrices, which of the following best describes the relationship between a camera's intrinsic parameters and its classification?
>
> A. A camera is considered uncalibrated if its intrinsic parameters are known but do not change.
> B. A camera is considered metric if its intrinsic parameters are known and remain constant. ✔
> C. The process of camera calibration is specifically used to determine only the extrinsic parameters.
> D. An ideal camera model is characterized by having more parameters than a Euclidean camera model.

Feedback: Item-writing flaws to fix (keep the same correct answer and evidence):
- Remove absolute words (only) from the options; a test-wise student rules such options out.

**Attempt 2** (revision 1) — judge mean 4.0, sent back; options the judge found correct: AB (marked B); rule-based flaws: none

> In the context of camera calibration matrices, which of the following best describes the relationship between a camera's intrinsic parameters and its classification?
>
> A. A camera is considered uncalibrated if its intrinsic parameters are unknown
> B. A camera is considered metric if its intrinsic parameters are known and remain constant ✔
> C. The process of camera calibration is used to determine the extrinsic parameters
> D. An ideal camera model is characterized by having more parameters than a Euclidean camera model

Feedback: Options judged true from the evidence: ['A', 'B'], but exactly one (the marked B) must be true. A: The evidence states 'If the intrinsics are unknown, we call the camera uncalibrated'. The question has two correct options (A and B) based on the provided evidence. Both 'uncalibrated' (intrinsics unknown) and 'metric' (intrinsics known and constant) are explicitly defined in the text. To fix this, you should rephrase option A to be clearly false (e.g., 'A camera is considered calibrated if its intrinsic parameters are unknown') so that B is the only correct answer.

**Attempt 3** (revision 2) — judge mean 5.0, passed; options the judge found correct: B (marked B); rule-based flaws: none

> In the context of camera calibration matrices, which of the following best describes the relationship between a camera's intrinsic parameters and its classification?
>
> A. A camera is considered calibrated if its intrinsic parameters are unknown
> B. A camera is considered metric if its intrinsic parameters are known and remain constant ✔
> C. The process of camera calibration is used to determine the extrinsic parameters
> D. An ideal camera model is characterized by having more parameters than a Euclidean camera model

Feedback: none

Final marked answer: **B**. Explanation: A camera is called metric if its intrinsics are known and do not change (3- Camera Parameters Extrinsics and Intrinsic, p.70). The other options are incorrect because: a camera is considered calibrated if the intrinsics are known, whereas it is uncalibrated if they are unknown (3- Camera Parameters Extrinsics and Intrinsic, p.70); the process of camera calibration is specifically the process of obtaining the intrinsics (3- Camera Parameters Extrinsics and Intrinsic, p.70); and an ideal camera model has 7 parameters, whereas a Euclidean camera model has 9 parameters (3- Camera Parameters Extrinsics and Intrinsic, p.69).

Frozen evaluator (Qwen): mean 4.4, grounded 5, correct_answer 5, clarity 3, distractor_quality 4, bloom_match 5, passed. Rule-based flaws of the final version: none.

## 4. The judge catches a double answer twice; the reviser fixes it on the last try

System: **multi-agent + IWF critic** · run `final1` · id `af9f757b` · topic: Points and Lines at Infinity · Bloom: understand

**Attempt 1** (revision 0) — judge mean 4.2, sent back; options the judge found correct: AB (marked B); rule-based flaws: absolute_terms

> In the context of projective geometry and homogeneous coordinates, what is true regarding parallel lines?
>
> A. Parallel lines have no intersection point in the Euclidean plane.
> B. All parallel lines meet at a single point at infinity. ✔
> C. Every pair of parallel lines intersects at a unique vanishing point that depends on the line's position.
> D. Parallel lines can only be represented using infinite coordinates.

Feedback: Options judged true from the evidence: ['A', 'B'], but exactly one (the marked B) must be true. A: This is a true statement in Euclidean geometry, but it does not address the context of projective geometry requested by the stem. None. The question is well-constructed and directly tests the core concept of the provided material.

**Attempt 2** (revision 1) — judge mean 4.2, sent back; options the judge found correct: BD (marked B); rule-based flaws: absolute_terms

> In the context of projective geometry and homogeneous coordinates, which of the following is true regarding parallel lines?
>
> A. Parallel lines can only be represented using infinite coordinates.
> B. All parallel lines meet at a single point at infinity. ✔
> C. Every pair of parallel lines intersects at a unique vanishing point that depends on the line's position.
> D. In Euclidean geometry, parallel lines have no intersection point.

Feedback: Options judged true from the evidence: ['B', 'D'], but exactly one (the marked B) must be true. D: This is a true statement about Euclidean geometry, but it does not describe the behavior within projective geometry as requested by the stem context. The question is well-constructed. Option D is a 'distractor' that is technically true in Euclidean geometry but irrelevant to the specific context of projective geometry requested in the stem, which makes it a good test of reading comprehension/contextual application. One minor note: Option C could be slightly more ambiguous as 'vanishing point' is often used synonymously with 'point at infinity', but B is the most direct and explicitly supported answer.

**Attempt 3** (revision 2) — judge mean 4.8, passed; options the judge found correct: C (marked C); rule-based flaws: absolute_terms

> In the context of projective geometry and homogeneous coordinates, which of the following is true regarding parallel lines?
>
> A. Parallel lines can only be represented using infinite coordinates.
> B. Every direction has exactly one vanishing point that depends on the line's position.
> C. All parallel lines meet at a single point at infinity. ✔
> D. In Euclidean geometry, parallel lines have no intersection point.

Feedback: The question is well-constructed. Option D is a 'distractor' that is technically true in Euclidean geometry but does not address the projective geometry context requested, which is a good way to test if students understand the shift in paradigm. The explanation is thorough and uses the evidence correctly.

Final marked answer: **C**. Explanation: In projective geometry, all parallel lines meet at one point at infinity (2- Homogeneous Coordinates, p.57; 2- Homogeneous Coordinates, p.58). While it is true that parallel lines have no intersection in the Euclidean plane, this is a property of Euclidean geometry and does not describe the specific behavior within the context of projective geometry requested. Furthermore, while every direction has exactly one vanishing point (2- Homogeneous Coordinates, p.9), the vanishing point is defined as the 'point at infinity' for those parallel lines, rather than being dependent on the line's position within that direction. Finally, points at infinity can be explicitly modeled using finite coordinates (2- Homogeneous Coordinates, p.11; 2- Homogeneous Coordinates, p.55).

Frozen evaluator (Qwen): mean 4.8, grounded 5, correct_answer 5, clarity 5, distractor_quality 4, bloom_match 5, passed. Rule-based flaws of the final version: absolute_terms.

## 5. A good question accepted on the first try

System: **multi-agent + IWF critic** · run `final1` · id `33e867d6` · topic: Homogeneous Coordinates Conversion · Bloom: analyze

> Given a point represented by the homogeneous 4D vector $\mathbf{X} = [6, 12, 18, 3]^T$, which of the following correctly describes its transformation into Euclidean space?
>
> A. The resulting 3D Euclidean vector is $[2, 4, 6]^T$. ✔
> B. The resulting 3D Euclidean vector is $[6/3, 12/3, 18/3, 1]^T$.
> C. The resulting 3D Euclidean vector is $[6, 12, 18]^T$.
> D. The resulting 3D Euclidean vector is $[2, 4, 6, 1]^T$.

In-loop judge: mean 5.0, correct options found: A; rule-based flaws: none

Final marked answer: **A**. Explanation: To transform a 4-element homogeneous vector $\mathbf{X} = [U, V, W, T]^T$ into its corresponding 3D Euclidean vector, one must divide the first three components by the fourth component ($T$) to produce a 3-element vector $[U/T, V/T, W/T]^T$. In this case, dividing $6, 12,$ and $18$ by $3$ yields $[2, 4, 6]^T$. The option representing the normalized homogeneous vector $[6/3, 12/3, 18/3, 1]^T$ is still in a 4-dimensional homogeneous form, not the final Euclidean space. The option $[6, 12, 18]^T$ fails to perform the necessary division by $T$, and $[2, 4, 6, 1]^T$ remains a 4-dimensional vector.

Frozen evaluator (Qwen): mean 5.0, grounded 5, correct_answer 5, clarity 5, distractor_quality 5, bloom_match 5, passed. Rule-based flaws of the final version: none.

## 6. No-RAG baseline: the longest option is the answer, and the question is not grounded

System: **single agent, no RAG** · run `final1` · id `fb349932` · topic: 2D Transformations & Line Equations · Bloom: analyze

> In the context of 2D transformations, what is the effect of 'shear' on a geometric shape?
>
> A. It changes the scale of the object uniformly
> B. It compensates for digital camera sensor alignment
> C. It distorts the shape by shifting points proportional to their distance from an axis ✔
> D. It rotates the object around the origin

Final marked answer: **C**. Explanation: Shear compensation is mentioned in the context of calibration matrices, implying shear is a transformation that affects coordinates based on position.

Frozen evaluator (Qwen): mean 3.0, grounded 1, correct_answer 2, clarity 5, distractor_quality 4, bloom_match 3, failed. Rule-based flaws of the final version: longest_option_correct, word_repeat.

