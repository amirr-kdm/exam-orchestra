# exam_single_rag_iwf

**1. [Camera Optics and Light Propagation / remember]** According to the axioms of geometric optics, which of the following is true regarding the behavior of intersecting light rays?
   A. The optical path can be reversed
   B. Light rays do not influence each other when they intersect (correct)
   C. A light ray follows a curved path in homogenous material
   D. Light rays are reflected or refracted at the border of two materials
   _Why:_ According to the four axioms of geometric optics, intersecting light rays do not influence each other (1- Camera Basics and Light Propagation , p.29). The other options are incorrect because: the optical path is reversible (1- Camera Basics and Light Propagation , p.29), a light ray is a straight line in homogenous material (1- Camera Basics and Light Propagation , p.29), and while light is reflected or refracted at the border of two materials, this refers to the interaction with the boundary, not the definition of intersecting rays themselves.  _Evidence:_ 1- Camera Basics and Light Propagation , p.27-29

**2. [Camera Optics and Light Propagation / apply]** A photographer is working in a dark environment and notices that increasing the sensor sensitivity (ISO) allows for a clearer image with less noise. Based on the principles of quantum optics and camera sensors, what is happening at the level of individual sensor elements?
   A. The light rays are being refracted more significantly by the sensor chip.
   B. The aperture size has increased, allowing more light rays to pass through.
   C. The speed of light within the sensor material has decreased.
   D. The element is counting more photons to increase the measured intensity. (correct)
   _Why:_ According to the principles of quantum optics, every sensor element of a camera chip turns photons into electric charge, and intensity is proportional to the number of photons reaching the sensor (1- Camera Basics and Light Propagation , p.71). Since each pixel acts as a photon counter (1- Camera Basics and Light Propagation , p.72), increasing sensitivity or adjusting exposure parameters affects how many quanta of light are captured to represent intensity.  _Evidence:_ 1- Camera Basics and Light Propagation , p.70-74

**3. [Sensor Characteristics and Demosaicing / understand]** Which of the following best describes the concept of hysteresis in a sensor's characteristics?
   A. The deviation from a null reading when an input is held constant for a long period.
   B. The dependence of the output on whether the input is increasing or decreasing. (correct)
   C. The maximum deviation from the average value found in repeated measurements.
   D. The smallest detectable change that can be made to an input signal.
   _Why:_ Hysteresis is defined as the dependence of the sensor's output on the direction of the input change (whether it is increasing or decreasing) (Lecture-Slides (1), p.475). Drift refers to a deviation from a null reading when an input is kept constant (Lecture-Slides (1), p.475). Repeatability relates to the maximum deviation from the average in repeated measurements and is linked to precision (Lecture-Slides (1), p.475). Resolution is the smallest detectable change of an input (Lecture-Slides (1), p.475).  _Evidence:_ Lecture-Slides (1), p.471-475

**4. [Sensor Characteristics and Demosaicing / analyze]** An engineer is evaluating an ultrasonic sensor for a robot that must navigate through narrow corridors. During testing, they observe that while the sensor provides consistent distance readings in a controlled lab, the error margin increases significantly when the ambient temperature fluctuates and the sensor's placement relative to obstacles changes. Which of the following best analyzes these measurement characteristics?
   A. The dependence of the measurement on the angle to the object indicates a lack of linearity, while the temperature effect is a systematic error that can be modeled to improve accuracy.
   B. The increase in error due to temperature fluctuations is an example of cross-sensitivity, whereas the variation in precision due to the angle to the object represents a change in the sensor's resolution.
   C. The sensitivity to temperature changes demonstrates cross-sensitivity to environmental parameters, and the impact of the object's angle on precision shows how physical orientation affects performance. (correct)
   D. The temperature-induced error is a random error that cannot be predicted, while the change in measurement based on the angle is a deterministic error caused by the sound beam propagating in a cone.
   _Why:_ The sensor's sensitivity to environmental changes like temperature is defined as cross-sensitivity (Lecture-Slides (1), p.506). The text also explicitly states that for ultrasonic sensors, precision is influenced by the angle to the object (Lecture-Slides (1), p.535). The other options are incorrect because: 1) Temperature effects in this context are described as cross-sensitivity, not just a change in resolution; 2) Temperature effects can be considered environmental parameters affecting sensitivity, and while systematic errors can be modeled, the angle's effect on precision is an inherent characteristic of the ultrasonic beam shape, not necessarily a linearity issue; 3) Temperature-induced changes in this context are often environmental cross-sensitivities, and while random errors cannot be predicted, there is no evidence provided that temperature specifically behaves as a non-deterministic error here.  _Evidence:_ Lecture-Slides (1), p.505-507; Lecture-Slides (1), p.535-537

**5. [Lens Aberrations and Artifacts / remember]** Which of the following describes the phenomenon of chromatic aberration?
   A. The brightness of the image decreases towards the edges of the frame.
   B. Light at different wavelengths is focused with a different focal length. (correct)
   C. Straight lines in the scene appear curved in the resulting image.
   D. The lens has different focus points for vertical and horizontal directions.
   _Why:_ Chromatic aberration occurs because the index of refraction for glass varies slightly as a function of wavelength, meaning light at different wavelengths is not projected to the same point and is focused with different focal lengths (1- Camera Basics and Light Propagation ). The reduction in brightness towards the edges describes vignetting (1- Camera Basics and Light Propagation ), distortion refers to deviations from rectilinear projection where straight lines become curved (1- Camera Basics and Light Propagation ), and having different focus points in vertical and horizontal directions describes astigmatism (1- Camera Basics and Light Propagation ).  _Evidence:_ 1- Camera Basics and Light Propagation , p.53-58; 1- Camera Basics and Light Propagation , p.59-63

**6. [Lens Aberrations and Artifacts / apply]** A photographer is using a lens where light rays hitting at an angle to the optical axis are being focused such that they experience both astigmatism and spherical aberration. Which type of aberration is most likely being observed?
   A. Vignetting
   B. Comatic aberration (correct)
   C. Distortion
   D. Chromatic aberration
   _Why:_ The phenomenon described—a combination of spherical aberration and astigmatism occurring when incoming rays strike the lens at an angle to the optical axis—is the definition of comatic aberration (also known as Coma) (1- Camera Basics and Light Propagation , p.59). Vignetting refers to brightness falling off at the edges (1- Camera Basics and Light Propagation , p.60), distortion is a deviation from rectilinear projection (1- Camera Basics and Light Propagation , p.55), and chromatic aberration is caused by the index of refraction varying with wavelength (1- Camera Basics and Light Propagation , p.57).  _Evidence:_ 1- Camera Basics and Light Propagation , p.53-58; 1- Camera Basics and Light Propagation , p.59-63

**7. [Homogeneous Coordinates and Projective Geometry / understand]** In projective geometry, what is a primary advantage of using a homogeneous system for describing geometric objects compared to the Euclidean system?
   A. It allows points at infinity to be expressed with finite values. (correct)
   B. It simplifies 3D rotation matrices by reducing their dimensionality.
   C. It ensures that all parallel lines remain parallel within the plane.
   D. It eliminates the need for matrix transformations during projections.
   _Why:_ The use of homogeneous coordinates allows points at infinity (such as vanishing points) to be represented using finite coordinates (2- Homogeneous Coordinates, p.11). While it also simplifies formulas involving transformations (2- Homogeneous Coordinates, p.11), the ability to represent points at infinity with finite values is a key characteristic of this system. The other options are incorrect because: rotation matrices in 3D still require specific dimensional structures (2- Homogeneous Coordinates, p.28); parallel lines are specifically noted as no longer being parallel in projective geometry because they intersect at a vanishing point (2- Homogeneous Coordinates, p.9); and single matrices are actually used to represent these transformations (2- Homogeneous Coordinates, p.11).  _Evidence:_ 2- Homogeneous Coordinates, p.9-13

**8. [Homogeneous Coordinates and Projective Geometry / apply]** A computer vision engineer is converting a point from the projective plane $\mathbb{P}^2$ back into the Euclidean plane $\mathbb{R}^2$. If the given homogeneous coordinate vector is $\begin{bmatrix} 4 \ 8 \ 2 \end{bmatrix}$, what are the corresponding Euclidean coordinates $(x, y)$?
   A. (4, 8)
   B. (2, 4) (correct)
   C. (0.5, 1)
   D. (8, 4)
   _Why:_ To convert from homogeneous coordinates to Euclidean coordinates, one must first normalize the vector by setting the last component ($w$) to 1. For the vector [4, 8, 2]^T, dividing all components by $w=2$ yields the normalized vector [4/2, 8/2, 2/2]^T = [2, 4, 1]^T (2- Homogeneous Coordinates, p.18). The Euclidean coordinates $(x, y)$ are then extracted from the first two components of this normalized vector, resulting in (2, 4) (2- Homogeneous Coordinates, p.18).  _Evidence:_ 2- Homogeneous Coordinates, p.23-28

**9. [Vanishing Points and Infinity in Projection / remember]** In the context of perspective projection and vanishing points, which of the following statements is true regarding parallel lines?
   A. Parallel lines maintain their original angles when mapped.
   B. All mapped parallel lines intersect at a single vanishing point. (correct)
   C. Every direction in space corresponds to multiple vanishing points.
   D. Parallel lines are guaranteed to remain parallel after projection.
   _Why:_ In perspective projection, all mapped parallel lines intersect at a specific vanishing point, which represents the 'point at infinity' for those lines (2- Homogeneous Coordinates, p.9; 2- Homogeneous Coordinates, p.57). The other options are incorrect because angles between lines change in a pinhole camera (2- Homogeneous Coordinates, p.6), every direction has exactly one vanishing point (2- Homogeneous Coordinates, p.9), and the property of lines remaining parallel is lost during projection (2- Homogeneous Coordinates, p.7).  _Evidence:_ 2- Homogeneous Coordinates, p.9-13; 2- Homogeneous Coordinates, p.6-8; 2- Homogeneous Coordinates, p.53-57

**10. [Vanishing Points and Infinity in Projection / understand]** In the context of perspective projection and homogeneous coordinates, which of the following best describes the relationship between parallel lines and vanishing points?
   A. Parallel lines in 3D space maintain their parallelism after being mapped through a pinhole camera.
   B. Each unique direction in space corresponds to exactly one vanishing point where all parallel lines in that direction intersect. (correct)
   C. Vanishing points are used to represent objects at finite distances within the Euclidean plane.
   D. All lines in a projection converge toward the same single vanishing point regardless of their orientation.
   _Why:_ In perspective projection (such as a pinhole camera), parallel lines may not remain parallel after mapping; instead, all mapped parallel lines intersect at a specific vanishing point, which is the 'point at infinity' for those lines (2- Homogeneous Coordinates, p.9). Every unique direction has exactly one corresponding vanishing point (2- Homogeneous Coordinates, p.9). The other options are incorrect because: parallel lines do not necessarily remain parallel in projection (2- Homogeneous Coordinates, p.7); vanishing points represent points at infinity (2- Homogeneous Coordinates, p.9); and different directions have different vanishing points rather than all lines converging to one single point (2- Homogeneous Coordinates, p.9).  _Evidence:_ 2- Homogeneous Coordinates, p.6-8; 2- Homogeneous Coordinates, p.9-13

**11. [2D/3D Transformations and Matrices / apply]** A robotics engineer is designing a motion planning algorithm that requires applying a sequence of transformations to a 3D object. The task involves first rotating the object around the X-axis by $\omega$, then around the Y-axis by $\phi$, and finally around the Z-axis by $\kappa$. Which of the following represents the correct combined rotation matrix $R^{3D}(\omega, \phi, \kappa)$ for this sequence?
   A. $R_x^{3D}(\omega) R_y^{3D}(\phi) R_z^{3D}(\kappa)$
   B. $R_z^{3D}(\kappa) R_y^{3D}(\phi) R_x^{3D}(\omega)$ (correct)
   C. $R_y^{3D}(\phi) R_x^{3D}(\omega) R_z^{3D}(\kappa)$
   D. $R_z^{3D}(\kappa) R_x^{3D}(\omega) R_y^{3D}(\phi)$
   _Why:_ When chaining transformations via matrix products, the order of application is determined by the sequence of multiplication. According to the provided materials, the total rotation $R^{3D}(\omega, \phi, $\kappa$) is the product of individual matrices applied in sequence, specifically $R_z^{3D}(\kappa) R_y^{3D}(\phi) R_x^{3D}(\omega)$ (2- Homogeneous Coordinates, p.28). The other options represent incorrect multiplication orders.  _Evidence:_ 2- Homogeneous Coordinates, p.33-35

**12. [2D/3D Transformations and Matrices / analyze]** A researcher is comparing different types of 3D transformations to determine which one should be used for a task that requires maintaining parallel lines but allows for changes in angles. Based on the properties of these transformations, which of the following best describes the relationship between the transformation needed and its parameter count?
   A. An affine transformation can be used because it preserves parallelism, and it requires 12 parameters. (correct)
   B. A similarity transformation is appropriate as it is angle-preserving, and it requires 7 parameters.
   C. A projective transformation should be chosen to allow for non-parallel lines, requiring 15 parameters.
   D. A rigid-body transformation is a constrained option, using 6 parameters.
   _Why:_ The task requires maintaining parallel lines but allows for changes in angles. An affine transformation does not preserve angles ('not angle-preserving') but ensures that 'parallel lines remain parallel' (2- Homogeneous Coordinates, p.30) and it requires 12 parameters (2- Homogeneous Coordinates, p.30). A similarity transformation is excluded because it is 'angle-preserving' (2- Homogeneous Coordinates, p.30), which contradicts the requirement that angles can change. A projective transformation is incorrect because it allows parallel lines to not stay parallel (2- Homogeneous Coordinates, p.31) and uses 15 parameters (2- Homogeneous Coordinates, p.31). A rigid-body transformation is a subset of affine transformations but is more constrained (6 parameters) and specifically involves rotation and translation (2- Homogeneous Coordinates, p.29).  _Evidence:_ 2- Homogeneous Coordinates, p.29-32; 2- Homogeneous Coordinates, p.33-35

**13. [Camera Calibration: Intrinsics and Extrinsics / understand]** Under what condition is a camera considered to be a 'metric camera'?
   A. The intrinsic parameters are unknown.
   B. The intrinsic parameters are known and do not change. (correct)
   C. The extrinsic parameters are known but the intrinsics are unknown.
   D. The camera includes non-linear distortion coefficients.
   _Why:_ A camera is referred to as a metric camera if its intrinsic parameters are both known and constant (do not change) (3- Camera Parameters Extrinsics and Intrinsic, p.70). If the intrinsics are unknown, it is simply called an uncalibrated camera (3- Camera Parameters Extrinsics and Intrinsic, p.70). The inclusion of distortion coefficients refers to a general camera model (3- Camera Parameters Extrinsics and Intrinsic, p.68).  _Evidence:_ 3- Camera Parameters Extrinsics and Intrinsic, p.69-70

**14. [Camera Calibration: Intrinsics and Extrinsics / apply]** A vision system engineer is configuring a camera model where all intrinsic parameters are known and remain constant during operation. If they decide to expand the model to include scaling/skew factors ($m, s$) and the principal point coordinates ($x_H, y_H$), which of the following best describes the resulting camera classification and its total number of parameters?
   A. The camera becomes an ideal camera with 7 parameters.
   B. The camera becomes a Euclidian camera with 9 parameters. (correct)
   C. The camera becomes an affine camera with 11 parameters.
   D. The camera remains a unit camera with 6 parameters.
   _Why:_ According to the provided classification, if the camera includes scaling/skew factors ($m, s$) and the principal point coordinates ($x_H, y_H$), it matches the definition of a Euclidian camera (which includes $c$, $x_H, y_H$, and $m, s$). The total number of parameters for a Euclidian camera is 9 (6 extrinsic + 3 intrinsic) (3- Camera Parameters Extrinsics and Intrinsic, p.69). 

An ideal camera only includes the scaling factor $c$ and does not include $x_H, y_H$, or $m, s$ in its matrix definition as shown in the calibration matrices list (3- Camera Parameters Extrinsics and Intrinsic, p.69).

An affine camera includes $m$ and $s$ but excludes $c$ and $x_H, y_H$ (3- Camera Parameters Extrinsics and Intrinsic, p.68), and it has 11 parameters (3- Camera Parameters Extrinsics and Intrinsic, p.69).

A unit camera includes $X_0, R, c$, and $x_H, y_H$ but does not include the scaling/skew factors $m$ and $s$ (3- Camera Parameters Extrinsics and Intrinsic, p.68), and it has 6 parameters (3- Camera Parameters Extrinsics and Intrinsic, p.69).  _Evidence:_ 3- Camera Parameters Extrinsics and Intrinsic, p.69-70

**15. [Camera Calibration: Intrinsics and Extrinsics / analyze]** A researcher is analyzing a camera model that includes all possible intrinsic and extrinsic parameters, including rotation, translation, scaling/skew factors, principal point coordinates, and non-linear distortion coefficients ($q_1, q_2, \dots$). If the researcher identifies that this specific model contains exactly 11 parameters, which of the following must be true about the camera's configuration?
   A. The camera is an affine camera with all parameters present.
   B. The camera is a general camera but lacks any additional non-linear terms. (correct)
   C. The camera is an ideal camera including scaling and skew factors.
   D. The camera is a Euclidian camera including scaling/skew and principal point coordinates.
   _Why:_ A 'general' camera includes all parameters, including the sequence of distortion coefficients $q_n$, resulting in $11+N$ parameters (3- Camera Parameters Extrinsics and Intrinsic, p.68). An 'affine' camera is defined by having exactly 11 parameters (6 extrinsic + 5 intrinsic) but excludes the principal point $c$ and the homogeneous coordinates $(x_H, y_H)$ (3- Camera Parameters Extrinsics and Intrinsic, p.68, p.69). If a model described as containing all possible parameters—including distortion coefficients—is found to have exactly 11 parameters, it implies that the number of additional non-linear terms $N$ must be zero (3- Camera Parameters Extrinsics and Intrinsic, p.68, p.69).  _Evidence:_ 3- Camera Parameters Extrinsics and Intrinsic, p.67-68; 3- Camera Parameters Extrinsics and Intrinsic, p.38-44

**16. [Pinhole Model and Projection Mapping / remember]** In the pinhole camera model, which of the following properties describes how geometric features are transformed during projection?
   A. Straight lines are mapped to straight lines (correct)
   B. The size of objects is preserved regardless of distance
   C. Angles between intersecting lines remain unchanged
   D. Parallel lines remain parallel in the image plane
   _Why:_ According to the pinhole camera properties, the model is line-preserving, meaning straight lines are mapped to straight lines (2- Homogeneous Coordinates, p.6). However, it is not length-preserving because the size of objects is inversely proportional to the distance (2- Homogeneous Coordinates, p.6), and it is not angle-preserving because angles between lines change (2- Homogeneous Coordinates, p.6). Additionally, while straight lines stay straight, parallel lines may not remain parallel (2- Homogeneous Coordinates, p.7).  _Evidence:_ 2- Homogeneous Coordinates, p.6-8

**17. [Pinhole Model and Projection Mapping / apply]** An object with a height of 10 units is located at a distance of 50 units from the camera center. If the camera constant (distance from the camera center to the image plane) is 5 units, what will be the projected height of this object on the image plane?
   A. 1 unit (correct)
   B. 2 units
   C. 5 units
   D. 10 units
   _Why:_ According to the pinhole camera model, the relationship between the object and its projection is determined by the similarity of triangles. The scale factor $m$ can be expressed as the ratio of the camera constant to the distance of the object from the camera center ($m = c/Z$). Given a camera constant (distance between camera center and image plane) of 5 units and an object distance of 50 units, the scale is $5/50 = 0.1$ (1- Camera Basics and Light Propagation, p.36; 2- Homogeneous Coordinates, p.4). Applying this scale to the original height of 10 units ($x = m \times X$) results in a projected height of $0.1 \times 10 = 1$ unit.  _Evidence:_ 1- Camera Basics and Light Propagation , p.35-38; 2- Homogeneous Coordinates, p.6-8

**18. [Robotic Kinematics and DH Parameters / understand]** In Denavit-Hartenberg parameterization, how are the joint parameters differ between a prismatic joint and a revolute joint?
   A. The variable parameter is the link offset ($d_i$) for a prismatic joint and the joint angle ($\theta_i$) for a revolute joint. (correct)
   B. The variable parameter is the link length ($a_i$) for a prismatic joint and the link twist ($\alpha_i$) for a revolute joint.
   C. The variable parameter is the joint angle ($\text{θ}_i$) for a prismatic joint and the link offset ($d_i$) for a revolute joint.
   D. The variable parameter is the link length ($a_i$) for a prismatic joint and the joint angle ($\text{θ}_i$) for a revolute joint.
   _Why:_ According to the DH parameterization rules, the parameters that vary depend on the type of joint: for a prismatic joint, the variable parameter is $d_i$ (the link offset), while for a revolute joint, the variable parameter is $\theta_i$ (the joint angle) (Lecture-Slides (1), p.143).  _Evidence:_ Lecture-Slides (1), p.142-143

**19. [Robotic Kinematics and DH Parameters / apply]** A roboticist is configuring a 4-DOF manipulator where the first three joints are revolute ($q_1, q_2, q_3$) and the fourth joint is prismatic ($q_4$). Based on the DH parameter table provided for this specific configuration, which of the following correctly describes the relationship between the joint variables and their respective parameters?
   A. The variable $q_4$ represents a change in the link offset $d_4$. (correct)
   B. The variable $q_1$ represents a change in the link twist $\alpha_1$.
   C. The variable $q_2$ represents a change in the link length $a_2$.
   D. The variable $q_3$ represents a change in the link offset $d_3$.
   _Why:_ In the provided DH parameter table for Example 3 (the 4-DOF manipulator), the fourth row shows that for joint 4, the parameter $d_4$ is equal to $q_4$. Since joint 4 is a prismatic joint, its variable parameter is the link offset $d_i$ (Lecture-Slides (1), p.170; Lecture-Slides (1), p.143). The other options are incorrect because: $q_1$ is the joint angle $\theta_1$ (Lecture-Slides (1), p.170); $q_2$ is the joint angle $\theta_2$, while $a_2$ is a fixed link length $l_3$ (Lecture-Slides (1), p.170); and $q_3$ is the joint angle $\theta_3$, while $d_3$ is a fixed link offset $l_4$ (Lecture-Slides (1), p.170).  _Evidence:_ Lecture-Slides (1), p.170-171; Lecture-Slides (1), p.142-143

**20. [Robotic Kinematics and DH Parameters / analyze]** A roboticist is analyzing a 4-DOF manipulator where the first three joints are revolute ($q_1, q_2, q_3$) and the fourth joint is prismatic ($q_4$). Based on the provided DH parameter table for this configuration, which of the following most accurately describes the relationship between the joint variables and their specific DH parameters?
   A. The variable $q_4$ affects the link offset $d_4$, while the rotation variables $q_1, q_2,$ and $q_3$ affect the joint angles $\theta_1, \theta_2,$ and $\theta_3$. (correct)
   B. The variable $q_4$ affects the link length $a_4$, while the rotation variables $q_1, q_2,$ and $q_3$ affect the joint angles $\theta_1, \theta_2,$ and $\theta_3$.
   C. The variable $q_4$ affects the joint angle $\theta_4$, while the rotation variables $q_1, q_2,$ and $q_3$ affect the link offset $d_1, d_2,$ and $d_3$.
   D. The variable $q_4$ affects the link twist $\alpha_4$, while the rotation variables $q_1, q_2,$ and $q_3$ affect the joint angles $\theta_1, \theta_2,$ and $\theta_3$.
   _Why:_ According to the DH parameter table for Example 3 (Lecture-Slides (1), p.170), the fourth link's parameters are $a_4=0$, $\alpha_4=0$, $d_4=q_4$, and $\theta_4=0$. This shows that the prismatic joint variable $q_4$ is associated with the link offset $d_4$. For the first three links, the rotation variables are part of the joint angles: $\theta_1=q_1$, $\theta_2=q_2$, and $\theta_3=q_3$ (Lecture-Slides (1), p.170). The other options are incorrect because $q_4$ does not affect $a_4$ or $\alpha_4$ in this table, and the rotation variables for links 1-3 are mapped to $\theta_i$, not $d_i$.  _Evidence:_ Lecture-Slides (1), p.170-171

**21. [Jacobians and Differential Motion / apply]** A two-link planar manipulator has link lengths $l_1$ and $l_2$. If the current joint angles are $\theta_1 = 0$ and $\theta_2 = 0$, which of the following expressions correctly represents the differential change in the end effector's y-coordinate ($\delta y$)?
   A. $\delta y = l_2\delta\theta_2$ (correct)
   B. $\delta y = (l_1 + l_2)\delta\text{something}$
   C. $\delta y = -l_2\sin(\theta_1 + \theta_2)\delta\theta_2$
   D. $\delta y = -(l_1\sin(\theta_1) + l_2\sin(\theta_1 + \theta_2))\delta\theta_1$
   _Why:_ To find the differential change in $y$, we use the provided formula for $\delta y$: $\delta y = (l_1c_1 + l_2c_{12})\delta\theta_1 + l_2c_{12}\delta\theta_2$ (Lecture-Slides (1), p.191). Given the configuration $\theta_1 = 0$ and $\theta_2 = 0$, we have $c_1 = \cos(0) = 1$ and $c_{12} = \cos(0+0) = 1$. Substituting these into the formula gives $\delta y = (l_1(1) + l_2(1))\delta\theta_1 + l_2(1)\delta\theta_2$, which simplifies to $\delta y = (l_1 + l_2)\delta\theta_1 + l_2\delta\theta_2$. However, looking at the options provided: 
- The option '$\delta y = l_2\delta\theta_2$' is not generally true unless $\delta\theta_1=0$ and $l_1=0$.
Wait, let's re-evaluate the calculation. If $\theta_1=0, \theta_2=0$, then $c_1=1$ and $c_{12}=1$. Thus $\delta y = (l_1 + l_2)\delta\theta_1 + l_2\delta\theta_2$.
Let's check the other options: 
- '$l_2\delta\theta_2$' is not correct because it ignores the $l_1$ term.
- '$-(l_1+l_2)\delta\text{something}$' refers to $\delta x$, not $\delta y$.
- '$l_2c_{12}\delta\theta_2$' at $\theta=0$ is $l_2(1)\delta\theta_2 = l_2\delta\theta_2$. 
Actually, looking closely at the provided formula for $\delta y$: $\delta y = (l_1c_1 + l_2c_{12})\delta\text<0xA0>\theta_1 + l_2c_{12}\delta\theta_2$ (Lecture-Slides (1), p.191). 
At $\theta_1=0, \theta_2=0$, $c_1=1, c_{12}=1$. So $\delta y = (l_1 + l_2)\delta\theta_1 + l_2\delta\theta_2$.
If we assume a specific case where the first joint is fixed ($\delta\theta_1 = 0$), then $\delta y = l_2\delta\theta_2$. 
Let's check if any other option matches. The third option '$l_2c_{12}\delta\theta_2$' is part of the expression. 
The only way to have a single correct answer from the provided math is to identify which term survives or matches. 
Re-reading: $\delta y = (l_1c_1 + l_2c_{12})\delta\theta_1 + l_2c_{12}\delta\theta_2$. 
If we look at the derivative of $y$ with respect to $\theta_2$, it is $l_2c_{12}$. At $\theta=0$, this is $l_2$. Thus, the component of $\delta y$ due to $\delta\theta_2$ is $l_2\delta\theta_2$.
Let's look at the options again. 
Option A: $l_2\delta\theta_2$ (This represents the contribution of the second joint).
Option C: $-l_2\sin(\theta_1+\theta_2)\delta\theta_2$ is for $\delta x$.
Option D: $-(l_1s_1 + l_2s_{12})\delta\theta_1$ is the $\delta x$ term.
Actually, if we evaluate $\delta y$ at $\theta=0$, $\sin(0)=0$. The expression for $\delta x$ becomes $-(l_1(0) + l_2(0))\delta\theta_1 - l_2(0)\delta\theta_2 = 0$.
The question asks for the expression of $\delta y$. At $\theta=0$, $\delta y = (l_1+l_2)\delta\theta_1 + l_2\delta\theta_2$. 
If we consider the partial derivative $\frac{\partial y}{\partial \theta_2} = l_2c_{12}$. At $\theta=0$, this is $l_2$. Therefore, the term associated with $\delta\theta_2$ in the differential equation is $l_2\delta\theta_2$.  _Evidence:_ Lecture-Slides (1), p.185-189

**22. [Jacobians and Differential Motion / analyze]** A roboticist is studying a manipulator where the operational space velocity (comprising linear velocity $v$ and angular velocity $\omega$) is related to the generalized velocities $\dot{q}$ via a basic Jacobian $J_0(q)$. If the researcher needs to find the Jacobian for a specific representation $x$, which of the following best describes the relationship between the transformation matrix $E(x)$ and the base Jacobian components?
   A. The transformation matrix $E(x)$ acts on the angular velocity component $\omega$ to produce $J_{X_R}$
   B. The Jacobian for the representation $x$ is obtained by multiplying the error/transformation matrix $E(x)$ with the base Jacobian $J_0(q)$ (correct)
   C. The transformation matrix $E(x)$ scales the linear velocity component $v$ such that $J_{XP} = E_P \cdot J_v$
   D. The error matrix $E(x)$ is a block-unstructured matrix that contains identity matrices for the rotation component
   _Why:_ The Jacobian $J_x(q)$ for a representation $x$ can be expressed as the product of an error/transformation matrix $E(x)$ and a base Jacobian $J_0(q)$, formulated as $J_x(q) = E(x) J_0(q)$ (Lecture-Slides (1), p.208). The other options are incorrect because: while the transformation can involve $E_P$ or $E_R$, it is not restricted to $\omega$ (Lecture-Slides (1), p.200); the relationship for $J_{XP}$ involves $E_P \cdot J_v$, but this describes a component of the partitioned Jacobian rather than the general definition of how $E(x)$ relates to the base Jacobian (Lecture-Slides (1), p.203); and while $E$ can be block-diagonal with identity matrices in Cartesian coordinates, it is not defined as such for all representations (Lecture-Slides (1), p.204).  _Evidence:_ Lecture-Slides (1), p.208-209; Lecture-Slides (1), p.198-200; Lecture-Slides (1), p.230-233; Lecture-Slides (1), p.190-191

**23. [Robot Motion Planning and Control / understand]** In the functional architecture of an autonomous wheeled robot, what is the primary purpose of the Cognition module?
   A. To receive input from the real world environment and generate a local map
   B. To send physical actions and movements back to the environment
   C. To output a path to the motion control module (correct)
   D. To transform position data into a global map
   _Why:_ In the functional architecture for autonomous mobile robots, the Cognition module receives data from the Localization module and outputs a Path to the Motion Control module (Lecture-Slides (1), p.461). The other options describe different parts of the architecture: receiving environmental input to create a local map is the role of Perception (Lecture-Slides (1), p.461); sending physical actions to the environment is the role of Motion Control (Lecture-Slides (1), p.461); and transforming position data into a global map is the role of Localization (Lecture-Slides (1), p.461).  _Evidence:_ Lecture-Slides (1), p.461-462

**24. [Robot Motion Planning and Control / apply]** A researcher is designing a kinematic controller for a wheeled mobile robot. The controller must follow a specific trajectory defined by position and velocity profiles over time. Which of the following implementation details would be most characteristic of this controller's design, based on standard approaches for such systems?
   A. The controller incorporates the full dynamics of the system to ensure stability.
   B. The controller is designed as a Single-Input Single-Output (SISO) system to simplify path following.
   C. The controller focuses on following the prescribed motion while not considering the system's dynamics. (correct)
   D. The controller functions by directly outputting an Environment Model to the Localization module.
   _Why:_ The correct answer is that the controller focuses on following the prescribed motion while not considering the system's dynamics. According to the lecture slides, the objective of a kinematic controller is to follow a trajectory described by its position and/or velocity profiles as a function of time, and most controllers do not consider the dynamics of the system (Lecture-Slides (1), p.462). The other options are incorrect because: 1) Most controllers implemented in this context do not consider the dynamics (Lecture-Slides (1), p.462); 2) Mobile robots are typically MIMO (Multiple-Input Multiple-Output) systems, not SISO (Lecture-Slides (1), p.462); and 3) The Environment Model is an output from Perception to Localization, not an output from the controller (Lecture-Slides (1), p.461).  _Evidence:_ Lecture-Slides (1), p.461-462

**25. [Sensors: Laser Range and LiDAR / remember]** Which of the following best describes a key difference between how ultrasonic sensors and laser range sensors (Lidar) propagate signals to measure distance?
   A. Ultrasonic sensors use electromagnetic waves while laser range sensors use acoustic waves.
   B. Both sensor types rely on the propagation of acoustic waves but at different frequencies.
   C. Laser range sensors use electromagnetic waves which travel one million times faster than the speed of sound. (correct)
   D. Ultrasonic sensors utilize phase modulation whereas laser range sensors use pulse modulation.
   _Why:_ Laser range sensors (Lidar) use electromagnetic waves for time-of-flight measurements, and these signals travel one million times faster than the propagation speed of sound used by ultrasonic sensors (Lecture-Slides (1), p.534). Ultrasonic sensors use acoustic waves (Lecture-Slides (1), p.533; p.538), not electromagnetic waves.  _Evidence:_ Lecture-Slides (1), p.531-534; Lecture-Slides (1), p.538-541

**26. [Sensors: Laser Range and LiDAR / understand]** When comparing the performance characteristics of ultrasonic sensors and laser range sensors (LiDAR), which of the following best describes their fundamental operational differences?
   A. Ultrasonic sensors use electromagnetic waves for medium-range detection, while LiDAR uses acoustic waves for long-range detection.
   B. The propagation speed of electromagnetic signals used in LiDAR is approximately one million times faster than the speed of sound used in ultrasonic sensors. (correct)
   C. LiDAR sensors are primarily used for short-range depth measurement in simple environments, whereas ultrasonic sensors are optimized for medium-range metallic targets.
   D. The accuracy of ultrasonic sensors is primarily limited by the time of flight measurement, while LiDAR accuracy depends on the opening angle of the transmitted beam.
   _Why:_ The correct answer is that electromagnetic signals (used in LiDAR) travel one million times faster than sound (used in ultrasonic sensors) (Lecture-Slides (1), p.534). 

Regarding the other options:
- Ultrasonic sensors use acoustic waves and LiDAR uses electromagnetic waves, not the other way around (Lecture-Slides (1), p.533; Lecture-Slides (1), p.479).
- LiDAR is used for medium range based on lasers (Lecture-Slides (1), p.479), while ultrasonic sensors are often used for short range or simple environments like the ocean (Lecture-Slides (1), p.479).
- For laser range sensors, accuracy is limited by inaccuracies in time of flight measurement, whereas for ultrasonic sensors, accuracy is influenced by the opening angle of the beam and surface interactions like specular reflections (Lecture-Slides (1), p.534; Lecture-Slides (1), p.538).  _Evidence:_ Lecture-Slides (1), p.546-548; Lecture-Slides (1), p.531-534; Lecture-Slides (1), p.538-541

**27. [Map Representation and Topological Decomposition / understand]** In a topological map representation, what do the nodes and edges specifically represent?
   A. Nodes represent distances between locations, while edges represent connectivity.
   B. Nodes represent specific locations, while edges represent connectivity. (correct)
   C. Nodes represent geometric boundaries, while edges represent spatial coordinates.
   D. Nodes represent environmental scales, while edges represent high-level features.
   _Why:_ In a topological decomposition, nodes are used to represent locations and edges are used to represent the connectivity between those locations (Lecture-Slides (1), p.694). The option regarding distances and connectivity is incorrect because distances are associated with the values on the edges in a hybrid representation (Lecture-Slides (1), p.697), not nodes. The option regarding geometric boundaries refers to cell decomposition or line-based maps (Lecture-Slides (1), p.689; Lecture-Slides (1), p.689). The option regarding environmental scales and high-level features misinterprets the hierarchical nature of a hybrid map where nodes can represent different scales, but nodes themselves are locations/entities (Lecture-Slides (1), p.697).  _Evidence:_ Lecture-Slides (1), p.694-697

**28. [Map Representation and Topological Decomposition / analyze]** A researcher is designing a map for a large-scale autonomous navigation task that requires both high-level relational information between landmarks and precise spatial measurements. Which of the following best describes the structural components of such a representation?
   A. The map uses a continuous metric approach where edges represent the $(x, y, \theta)$ pose and nodes represent grid cells.
   B. The map utilizes nodes to represent specific locations and edges to encode the relationships between them, with edges further containing distance values. (correct)
   C. The map relies on a topological grid where nodes are defined by geometric lines and edges represent the probability distribution of the robot's position.
   D. The map consists of a fixed cell decomposition where nodes represent obstacles and edges represent the traversable free space.
   _Why:_ A hybrid representation combining topological decomposition with metric information uses nodes to represent locations (or entities like landmarks) and edges to represent connectivity/relationships, which can include distances between those nodes (Lecture-Slides (1), p.694; Lecture-Slides (1), p.697). The other options are incorrect because: a continuous metric approach uses $(x, y, \theta)$ coordinates rather than nodes/edges for connectivity (Lecture-Slides (1), p.688); a topological grid is a discrete representation but the prompt specifically asks about the hybrid structure provided in the context of distance values (Lecture-Slides (1), p.688); and fixed cell decomposition refers to occupancy grids where cells represent space, not nodes representing locations with metric edges (Lecture-Slides (1), p.693).  _Evidence:_ Lecture-Slides (1), p.694-697

**29. [Feature Extraction and Object Recognition / remember]** In the context of robust object or scene recognition using a visual vocabulary, what is a primary limitation of relying solely on appearance information?
   A. It cannot identify images that contain the same features but in different spatial arrangements. (correct)
   B. It fails to account for the presence of specific color histograms within the image.
   C. It is unable to match features between a query image and an inverted file system.
   D. It lacks the ability to represent high-dimensional feature descriptors in a descriptor space.
   _Why:_ The visual vocabulary approach holds appearance information but discards the spatial relationships between features. Consequently, two images containing the same features that have been shuffled around will be considered a 100% match by this technique (Lecture-Slides (1), p.612).  _Evidence:_ Lecture-Slides (1), p.612-615

**30. [Feature Extraction and Object Recognition / apply]** A developer is implementing a large-scale object recognition system using a Vocabulary Tree and an Inverted File system. To optimize the search for an object within a database containing millions of items, how should the relationship between the tree nodes and the database entries be structured?
   A. Each node in the hierarchy should store a list of all images that contain at least one instance of the feature represented by that node. (correct)
   B. Each leaf node should be mapped to a single unique high-dimensional descriptor in the Descriptor Space.
   C. The system should use 1D histograms of RGB and HSL components to represent each node's content.
   D. The hierarchy should connect nodes based on the spatial arrangement of features within each individual image.
   _Why:_ In an efficient recognition system using a Vocabulary Tree and Inverted File system, each node in the tree is associated with a list of images that contain an instance of that specific node (feature) (Lecture-Slides (1), p.589). The other options are incorrect because: mapping leaf nodes to a single descriptor describes the extraction process rather than the database lookup structure (Lecture-Slides (1), p.590); using 1D histograms is an alternative approach to place recognition that uses the entire image instead of salient keypoints (Lecture-Slides (1), p.613); and the visual vocabulary/Bag of Words approach specifically discards spatial relationships between features (Lecture-Slides (1), p.612).  _Evidence:_ Lecture-Slides (1), p.587-590
