# exam_multi_iwf

**1. [Camera Optics and Light Propagation / remember]** Which of the following are the three models used to describe light propagation in physics?
   A. Wave optics, particle/quantum optics, and geometric/ray optics (correct)
   B. Geometric/ray optics, electromagnetic theory, and quantum mechanics
   C. Particle/quantum optics, wave-particle duality, and Fresnel reflection
   D. Refraction, reflection, and wave-particle duality
   _Why:_ According to the provided text, there are three models used to describe light propagation in physics: geometric or ray optics, wave optics based on $\text{Maxwell's equations}$, and particle/quantum optics based on the wave–particle duality (1- Camera Basics and Light Propagation , p.27). The other options incorrectly combine these models with specific phenomena like Fresnel reflection or different physical theories.  _Evidence:_ 1- Camera Basics and Light Propagation , p.27-29

**2. [Camera Optics and Light Propagation / apply]** A light ray travels from a vacuum into a glass material with an index of refraction $n > 1$. According to the axioms of geometric optics, what is the behavior of the light ray at the boundary between these two materials?
   A. The light ray will continue in a straight line without any change in direction at the boundary.
   B. The light ray will be reflected or refracted at the border. (correct)
   C. The light ray will follow a path that is not the fastest possible route through the glass.
   D. The light ray will maintain its original speed as it enters the glass material.
   _Why:_ According to the axioms of geometric optics, when a light ray reaches the border between two homogeneous materials, it is either reflected (Fresnel reflection) or refracted (Snell's law) (1- Camera Basics and Light Propagation, p.29). The other options are incorrect because: a light ray is a straight line only within a homogeneous material, but changes direction at boundaries (1- Camera Basics and Light Propagation, p.29); light travels along the fastest path (1- Camera Basics and Light Propagation, p.30); and the speed of light $v$ depends on the index of refraction $n$, meaning it will change when entering a material with a different $n$ (1- Camera Basics and Light Propagation, p.30).  _Evidence:_ 1- Camera Basics and Light Propagation , p.27-29; 1- Camera Basics and Light Propagation , p.30-34

**3. [Sensor Characteristics and Demosaicing / understand]** Which of the following best describes the concept of 'drift' in a sensor's characteristics?
   A. the ratio of output change to input change
   B. the smallest detectable change of input
   C. the dependence of output on the direction of input change
   D. the deviation from a null reading when input is kept constant (correct)
   _Why:_ Drift is defined as the deviation from a null reading when the input is kept constant long enough (Lecture-Slides (1), p.475). The ratio of output change to input change refers to sensitivity (Lecture-Slides (1), p.506). The smallest detectable change of input refers to resolution (Lecture-Slides (1), p.475). The dependence of output on the direction of input change refers to hysteresis (Lecture-Slides (1), p.475).  _Evidence:_ Lecture-Slides (1), p.471-475

**4. [Sensor Characteristics and Demosaicing / analyze]** A roboticist is evaluating a sensor's performance in an environment subject to significant temperature fluctuations. Which characteristic should they investigate to determine if environmental changes are causing unintended output variations unrelated to the primary measurement parameter?
   A. Hysteresis
   B. Cross-sensitivity (correct)
   C. Repeatability
   D. Linearity
   _Why:_ Cross-sensitivity refers to the sensitivity of a sensor to other environmental parameters, such as temperature or magnetic fields, which can cause unintended responses when those parameters change (Lecture-Slides (1), p.506). Hysteresis describes how the output depends on the direction of input change (Lecture-Slides (1), p.475). Repeatability relates to the maximum deviation in repeated measurements and is a component of precision (Lecture-Slides (1), p.475). Linearity refers to how closely the characteristic curve follows a straight line (Lecture-Slides (1), p.475).  _Evidence:_ Lecture-Slides (1), p.505-507; Lecture-Slides (1), p.471-475

**5. [Lens Aberrations and Artifacts / remember]** Which type of aberration is characterized by light at different wavelengths being focused at different focal lengths?
   A. Astigmatism
   B. Chromatic aberration (correct)
   C. Vignetting
   D. Spherical aberration
   _Why:_ Chromatic aberration occurs because the index of refraction for glass varies slightly as a function of wavelength, meaning light at different wavelengths is not projected to the same point and is focused with a different focal length (1- Camera Basics and Light Propagation , p.57). Astigmatism involves different focus points in vertical and horizontal directions (1- Camera Basics and Light Propagation , p.58). Vignetting refers to the fall off of brightness towards the edge of the image (1- Camera Basics and Light Propagation , p.60). Spherical aberration is caused by increased refraction of light rays when they strike a lens (1- Camera Basics and Light Propagation , p.56).  _Evidence:_ 1- Camera Basics and Light Propagation , p.53-58

**6. [Lens Aberrations and Artifacts / apply]** A photographer notices that light rays entering a lens at an angle to the optical axis are resulting in a complex blur that combines both astigmatism and spherical aberration. Which specific type of aberration is being observed?
   A. Comatic aberration (correct)
   B. Vignetting
   C. Chromatic aberration
   D. Distortion
   _Why:_ The scenario describes a combination of spherical aberration and astigmatism occurring when rays strike the lens at an angle to the optical axis, which is the definition of comatic aberration (also known as coma) (1- Camera Basics and Light Propagation , p.59). Vignetting refers to brightness fall-off at the edges (1- Camera Basics and Light Propagation , p.60), chromatic aberration involves different wavelengths focusing at different points due to varying refractive indices (1- Camera Basics and Light Propagation , p.57), and distortion is a deviation from rectilinear projection where straight lines are not preserved (1- Camera Basics and Light Propagation , p.55).  _Evidence:_ 1- Camera Basics and Light Propagation , p.53-58; 1- Camera Basics and Light Propagation , p.59-63

**7. [Homogeneous Coordinates and Projective Geometry / understand]** In the context of projective geometry and vanishing points, which of the following statements best describes how parallel lines behave under central projection?
   A. Parallel lines remain strictly parallel in the projected image.
   B. All mapped parallel lines intersect at a specific vanishing point. (correct)
   C. Each direction is represented by multiple intersecting points at infinity.
   D. The distance between parallel lines increases as they approach the vanishing point.
   _Why:_ In projective geometry, parallel lines are no longer considered parallel; instead, all mapped parallel lines intersect at a single point known as the vanishing point (2- Homogeneous Coordinates, p.9). Each direction has exactly one such vanishing point, which serves as the 'point at infinity' for those specific parallel lines (2- Homogeneous Coordinates, p.9).  _Evidence:_ 2- Homogeneous Coordinates, p.9-13

**8. [Homogeneous Coordinates and Projective Geometry / apply]** You are given a homogeneous coordinate vector $\begin{bmatrix} 4 \ 8 \ 2 \end{bmatrix}$ representing a point in 3D space. What are its corresponding Euclidean coordinates?
   A. (4, 8)
   B. (2, 4) (correct)
   C. (0.5, 1)
   D. (4, 8, 2)
   _Why:_ To convert from homogeneous coordinates to Euclidean coordinates, you must first normalize the vector by dividing the components by the last element ($w$). In this case, dividing the vector $\begin{bmatrix} 4 \ 8 \ 2 \ \end{bmatrix}$ by 2 results in the normalized vector $\begin{bmatrix} 4/2 \ 8/2 \ 2/2 \ \end{bmatrix} = \begin{bmatrix} 2 \ 4 \ 1 \ \end{bmatrix}$. The Euclidean coordinates are then extracted from the first $n$ components of this normalized vector, which are (2, 4) (2- Homogeneous Coordinates, p.18). The option (4, 8) is incorrect because it does not account for the normalization step (2- Homogeneous Coordinates, p.18). The option (0.5, 1) is incorrect as it results from dividing by the wrong factor or incorrectly scaling. The option (4, 8, 2) is incorrect because Euclidean coordinates for a point in $\mathbb{R}^3$ are represented by 3-dimensional vectors, not the 4-dimensional homogeneous vector itself (2- Homogeneous Coordinates, p.14).  _Evidence:_ 2- Homogeneous Coordinates, p.9-13; 2- Homogeneous Coordinates, p.14-18; 2- Homogeneous Coordinates, p.23-28

**9. [Vanishing Points and Infinity in Projection / remember]** In perspective projection, what is the relationship between lines that are parallel in 3D space when they are mapped to a 2D image?
   A. They remain parallel in the projected image.
   B. They intersect at a single point. (correct)
   C. They maintain their original angles from the 3D space.
   D. Each pair of lines follows a different direction.
   _Why:_ In perspective projection, parallel lines are no longer parallel; instead, all mapped parallel lines intersect at a specific vanishing point (2- Homogeneous Coordinates, p.9). The other options are incorrect because: angles between lines change in a pinhole camera (2- Homogeneous Coordinates, p.6), and every direction has exactly one unique vanishing point (2- Homogeneous Coordinates, p.9).  _Evidence:_ 2- Homogeneous Coordinates, p.9-13; 2- Homogeneous Coordinates, p.6-8

**10. [Vanishing Points and Infinity in Projection / understand]** In the context of perspective projection, how are parallel lines represented in the projected image?
   A. They remain parallel.
   B. They intersect at a single vanishing point. (correct)
   C. They are mapped to straight lines that do not meet.
   D. They are transformed into points at infinity.
   _Why:_ In perspective projection (such as a pinhole camera), parallel lines are no longer parallel in the projected image; instead, all mapped parallel lines intersect at a single vanishing point, which represents the 'point at infinity' for those specific lines (2- Homogeneous Coordinates, p.9; 2- Homogeneous Coordinates, p.8). While it is true that points at infinity can be represented using finite coordinates (2- Homogeneous Coordinates, p.11), the behavior of parallel lines themselves is defined by their convergence at the vanishing point.  _Evidence:_ 2- Homogeneous Coordinates, p.9-13; 2- Homogeneous Coordinates, p.6-8; 2- Homogeneous Coordinates, p.58-60; 2- Homogeneous Coordinates, p.53-57

**11. [2D/3D Transformations and Matrices / apply]** An affine transformation in 3D is a type of transformation where parallel lines remain parallel. How many parameters are required to fully describe this specific type of transformation?
   A. 6 parameters
   B. 7 parameters
   C. 12 parameters (correct)
   D. 15 parameters
   _Why:_ An affine transformation is characterized by the property that parallel lines remain parallel, though it does not preserve angles (2- Homogeneous Coordinates, p.30). This specific transformation requires 12 parameters, which consist of 3 translations, 3 rotations, 3 scales, and 3 shears (2- Homogeneous Coordinates, p.30). In comparison, a rigid body transformation requires 6 parameters (2- Homogeneous Coordinates, p.29), a similarity transformation requires 7 parameters (2- Homogeneous Coordinates, p.30), and a projective transformation requires 15 parameters (2- Homogeneous Coordinates, p.31).  _Evidence:_ 2- Homogeneous Coordinates, p.29-32; 2- Homogeneous Coordinates, p.23-28; 2- Homogeneous Coordinates, p.33-35; 3- Camera Parameters Extrinsics and Intrinsic, p.67-68

**12. [2D/3D Transformations and Matrices / analyze]** In a hierarchy of 3D transformations, if we transition from an affine transformation to a projective transformation by adding specific parameters, what is the primary geometric consequence observed in the resulting mapping?
   A. The transformation becomes angle-preserving but no longer maintains parallel lines.
   B. Parallel lines are no longer guaranteed to remain parallel. (correct)
   C. The number of degrees of freedom increases from 12 to 15, but the transformation remains constrained to preserve all straight lines.
   D. The transformation loses the property of keeping parallel lines parallel while maintaining the ability to preserve angles.
   _Why:_ An affine transformation is characterized by the fact that parallel lines remain parallel (2- Homogeneous Coordinates, p.30). A projective transformation is described as an 'affine transformation + 3 parameters' and these specific three parameters are the reason that parallel lines may not stay parallel (2- Homogeneous Coordinates, p.31). Therefore, moving from affine to projective introduces the property where parallel lines can diverge or converge.  _Evidence:_ 2- Homogeneous Coordinates, p.29-32

**13. [Camera Calibration: Intrinsics and Extrinsics / understand]** Which of the following best describes a camera that is considered 'calibrated'?
   A. A camera where the intrinsic parameters are unknown
   B. A camera where the intrinsic parameters are known and do not change (correct)
   C. A camera where the extrinsic parameters have been determined
   D. A camera where the intrinsic parameters are known but vary over time
   _Why:_ A camera is called calibrated if its intrinsic parameters are known (3- Camera Parameters Extrinsics and Intrinsic, p.70). If these intrinsic parameters are both known and do not change, the camera is specifically referred to as a metric camera (3- Camera Parameters Extrinsics and Intrinsic, p.70). A camera with unknown intrinsics is called uncalibrated (3- Camera Parameters Extrinsics and Intrinsic, p.70).  _Evidence:_ 3- Camera Parameters Extrinsics and Intrinsic, p.69-70

**14. [Camera Calibration: Intrinsics and Extrinsics / apply]** A researcher is analyzing a camera model where the intrinsic parameters include a scaling factor $c$, skew/scaling factors $m$ and $s$, and homogeneous coordinates $x_H$ and $y_H$. Based on the provided calibration matrix structures, how many total parameters are required to define this specific camera's calibration matrix?
   A. 7
   B. 9
   C. 11 (correct)
   D. 13
   _Why:_ The researcher is describing an affine camera. According to the calibration matrices details, the affine camera matrix $\text{K} = \begin{bmatrix} c & cs & x_H \\ 0 & c(1+m) & y_H \\ 0 & 0 & 1 \end{bmatrix}$ has a total of 11 parameters (6 extrinsic + 5 intrinsic) (3- Camera Parameters Extrinsics and Intrinsic, p.69). The parameters include $c$, $s$, $x_H$, $y_H$, and $m$ as part of the intrinsic set, along with the 6 extrinsic parameters ($X, Y, Z, \omega, \phi, \kappa$) (3- Camera Parameters Extrinsics and Intrinsic, p.68).  _Evidence:_ 3- Camera Parameters Extrinsics and Intrinsic, p.69-70

**15. [Camera Calibration: Intrinsics and Extrinsics / analyze]** A camera model is defined by its extrinsic parameters ($X_0$ and $R$) and intrinsic parameters including the scaling factor $c$, the skew $s$, the coordinate pair $(x_H, y_H)$, and the parameter $m$. Which of the following best describes this camera model?
   A. It is an affine camera. (correct)
   B. It is a unit camera.
   C. It is an ideal camera.
   D. It is a Euclidian camera.
   _Why:_ Based on the calibration matrices and parameter definitions:
- An affine camera includes $X_0$, $R$, $c$, $s$, $x_H$, $y_H$, and $m$ (3- Camera Parameters Extrinsics and Intrinsic, p.69).
- A unit camera only includes $X_0$, $R$, $c$, and $x_H, y_H$, without the skew ($s$) or $m$ parameters (3- Camera Parameters Extrinsics and Intrinsic, p.68).
- An ideal camera includes $X_0$, $R$, $c$, $x_H, y_H$, and $m, s$, but its matrix specifically shows only the scaling factor $c$ as an intrinsic parameter (3- Camera Parameters Extrinsics and Intrinsic, p.69).
- A Euclidian camera includes $X_0$, $R$, $c$, $x_H, y_H$, and $m, s$, but its matrix specifically shows $c, x_H,$ and $y_H$ (3- Camera Parameters Extrinsics and Intrinsic, p.69).  _Evidence:_ 3- Camera Parameters Extrinsics and Intrinsic, p.67-68; 3- Camera Parameters Extrinsics and Intrinsic, p.69-70

**16. [Pinhole Model and Projection Mapping / remember]** In the context of the pinhole camera model, which of the following best describes the geometric property regarding lines?
   A. Parallel lines are mapped to parallel lines
   B. Straight lines are mapped to straight lines (correct)
   C. The angles between intersecting lines are preserved
   D. The lengths of all line segments are preserved
   _Why:_ According to the pinhole camera properties, the model is line-preserving, meaning straight lines are mapped to straight lines (2- Homogeneous Coordinates, p.6). However, it is not length-preserving as object size is inversely proportional to distance (2- Homogeneous Coordinates, p.6), it is not angle-preserving because angles between lines change (2- Homogeneous Coordinates, p.6), and parallel lines may not remain parallel in perspective projection (2- Homogeneous Coordinates, p.7).  _Evidence:_ 2- Homogeneous Coordinates, p.6-8; 2- Homogeneous Coordinates, p.1-5

**17. [Pinhole Model and Projection Mapping / apply]** In a pinhole camera model, if an object's distance from the camera center is doubled while all other camera parameters remain constant, how will the size of its projection on the image plane change?
   A. The projected size will be halved. (correct)
   B. The projected size will be doubled.
   C. The projected size will remain the same.
   D. The projected size will decrease by a factor of four.
   _Why:_ According to the properties of the pinhole camera model, the projection is not length-preserving because the size of objects is inversely proportional to the distance from the camera (2- Homogeneous Coordinates, p.6). Therefore, doubling the distance results in a projected size that is half of the original size.  _Evidence:_ 2- Homogeneous Coordinates, p.1-5

**18. [Robotic Kinematics and DH Parameters / understand]** In the Denavit-Hartenberg parameterization for a robotic manipulator, which of the following correctly identifies how joint parameters are distinguished from link parameters?
   A. The variable parameter is the joint offset $d_i$ for prismatic joints and the joint angle $\theta_i$ for revolute joints, while link parameters consist of length $a_i$ and twist $\alpha_i$. (correct)
   B. The variable parameter is the link length $a_i$ for revolute joints and the link twist $\alpha_i$ for prismatic joints.
   C. The joint parameters are defined by the distance between origins $d_i$, while link parameters are defined solely by the rotation angle $\theta_i$.
   D. Link parameters $a_i$ and $\alpha_i$ change based on the joint motion, whereas joint parameters $d_i$ and $\theta_i$ remain constant for a given manipulator.
   _Why:_ According to the DH parameterization rules, link parameters consist of length ($a_i$) and twist ($\alpha_i$), while joint parameters consist of offset ($d_i$) and angle ($\theta_i$). Specifically, for a prismatic joint, the variable parameter is the offset $d_i$, and for a revolute joint, the variable parameter is the angle $\theta_i$ (Lecture-Slides (1), p.142, p.143).  _Evidence:_ Lecture-Slides (1), p.142-143

**19. [Robotic Kinematics and DH Parameters / apply]** A robotic manipulator contains a prismatic joint at link 4. Based on the principles of Denavit-Hartenberg parameterization, which parameter is considered the variable for this specific joint?
   A. the link length $a_4$
   B. the link twist $\alpha_4$
   C. the link offset $d_4$ (correct)
   D. the joint angle $\theta_4$
   _Why:_ In Denavit-Hartenberg parameterization, the type of joint determines which parameter is variable. For a prismatic joint, the link offset $d_i$ is the variable parameter (Lecture-Slides (1), p.143). The other parameters like link length ($a_i$), link twist ($\alpha_i$), and joint angle ($\theta_i$) are associated with different types of motion or fixed geometry.  _Evidence:_ Lecture-Slides (1), p.142-143

**20. [Robotic Kinematics and DH Parameters / analyze]** In a robotic manipulator where the fourth joint ($q_4$) is identified as a prismatic joint, which Denavit-Hartenberg parameter serves as the variable component in the kinematic description?
   A. the link twist $\alpha_4$
   B. the link length $a_4$
   C. the link offset $d_4$ (correct)
   D. the joint angle $\theta_4$
   _Why:_ According to the DH parameter definitions, for a prismatic joint, the variable component is the link offset $d_i$ (Lecture-Slides (1), p.143). This is further supported by Example 3, which shows that for the fourth joint $q_4$, the parameter $d_4$ is equal to $q_4$ (Lecture-Slides (1), p.170). The other parameters, such as link length ($a_i$), link twist ($\alpha_i$), and joint angle ($\theta_i$) for a prismatic joint, are typically constants or not the primary variable of translation.  _Evidence:_ Lecture-Slides (1), p.142-143; Lecture-Slides (1), p.170-171

**21. [Jacobians and Differential Motion / apply]** A robot manipulator has a joint coordinate vector $\mathbf{q}$ and an end-effector position vector $\mathbf{x} = f(\mathbf{q})$. If you are given the partial derivatives of each component $f_i$ with respect to each joint coordinate $q_j$, how would you construct the Jacobian matrix $J(q)$ to relate the joint velocities $\dot{\mathbf{q}}$ to the end-effector velocity $\dot{\mathbf{x}}$?
   A. By setting the element at row $i$ and column $j$ of the matrix to be the partial derivative $\frac{\partial f_i}{\partial q_j}$. (correct)
   B. By setting the element at row $j$ and column $i$ of the matrix to be the partial derivative $\frac{\partial f_i}{\partial q_j}$.
   C. By calculating the time derivative of each function $f_i(q)$ and placing them in a diagonal matrix.
   D. By summing all partial derivatives $\frac{\partial f_i}{\partial q_j}$ into a single scalar value for each joint.
   _Why:_ The Jacobian matrix $J$ is defined such that its elements $J_{ij}$ are the partial derivatives of the $i$-th component of the function with respect to the $j$-th generalized coordinate, expressed as $J_{ij}(q) = \frac{\partial}{\partial q_j} f_i(q)$ (Lecture-Slides (1), p.190). This matrix is then used in the linear relationship $\dot{\mathbf{x}} = J(q)\dot{\mathbf{q}}$ (Lecture-Slides (1), p.190; Lecture-Slides (1), p.208). The other options are incorrect because they either swap the row/column indices, describe a diagonal matrix which does not account for all dependencies, or incorrectly reduce the matrix to a scalar.  _Evidence:_ Lecture-Slides (1), p.190-191

**22. [Jacobians and Differential Motion / analyze]** Consider a robotic system where the velocities of the end-effector are described by a representation $x$ with a Jacobian $J_x(q)$. If this Jacobian is decomposed into an error/transformation matrix $E(x)$ and a base Jacobian $J_0(q)$, which of the following correctly describes the relationship between the time derivative of the generalized coordinates $\dot{q}$ and the resulting velocity components $[v, w]^T$?
   A. The vector $[v, w]^T$ is related to $\dot{q}$ through the base Jacobian $J_0(q)$ such that $[v, w]^T = J_0(q) \dot{q}$. (correct)
   B. The transformation matrix $E(x)$ acts as the base Jacobian $J_0(q)$ when calculating the velocity of the representation $x$.
   C. The time derivative $\dot{x}$ is obtained by multiplying the base Jacobian $J_0(q)$ by the error matrix $E(x)$.
   D. The components $v$ and $w$ are independent of the generalized velocities $\dot{q}$ when using the decomposition $J_x(q) = E(x) J_0(q)$.
   _Why:_ The correct answer is that the vector $[v, w]^T$ is related to $\dot{q}$ via the formula $[v, w]^T = J_0(q) \dot{q}$, which defines the 'Basic Jacobian' relationship (Lecture-Slides (1), p.208). 

Other options are incorrect because:
- The transformation matrix $E(x)$ is a multiplier used to relate the base Jacobian to the specific representation Jacobian ($J_x = E J_0$), it is not the base Jacobian itself (Lecture-Slides (1), p.208).
- The relationship for the derivative of the representation $\dot{x}$ is $\dot{x} = J_x(q) \dot{q}$, where $J_x$ is the product of $E(x)$ and $J_0(q)$, not by multiplying $J_0$ by $E$ to get $\dot{x}$ (Lecture-Slides (1), p.208).
- The components $v$ and $w$ are explicitly linked to the generalized velocities $\dot{q}$ through the Jacobian matrix (Lecture-Slides (1), p.190; Lecture-Slides (1), p.208).  _Evidence:_ Lecture-Slides (1), p.208-209

**23. [Robot Motion Planning and Control / understand]** In the functional architecture for autonomous mobile robots, which module is responsible for receiving a path from the Cognition module and executing physical movement in the environment?
   A. Perception
   B. Localization
   C. Motion Control (correct)
   D. Cognition
   _Why:_ According to the functional architecture, the Motion Control module receives a Path from the Cognition module and sends an arrow back to the Real World Environment, representing physical action/movement (Lecture-Slides (1), p.461). The Perception module outputs an environment model to Localization; Localization outputs position/global map to Cognition; and Cognition outputs the path to Motion Control.  _Evidence:_ Lecture-Slides (1), p.461-462

**24. [Robot Motion Planning and Control / apply]** A designer is developing a kinematic controller for a new wheeled mobile robot. Which of the following describes the primary objective and a significant technical difficulty the designer must address during implementation?
   A. The controller must follow a trajectory defined by position or velocity profiles over time, while accounting for the system's non-holonomic nature. (correct)
   B. The controller must minimize energy consumption and avoid obstacles, while managing the multi-input multi-output (MIMO) nature of the robot.
   C. The controller must determine if a one-step path exists between two stances, while managing the complex dynamics of the system.
   D. The controller must ensure high speed and load capacity, while overcoming the restrictions on the roughness of the path.
   _Why:_ The correct answer is that a kinematic controller's objective is to follow a trajectory described by position and/or velocity profiles as a function of time (Lecture-Slides (1), p.462), and motion control for wheeled robots is difficult because they are typically non-holonomic systems (Lecture-Slides (1), p.462). The other options include incorrect pairings: while energy minimization and obstacle avoidance are challenges for manipulators (Lecture-Slides (1), p.11), the specific objective of a kinematic controller is trajectory following; one-step planning refers to determining paths between stances in multi-step planning (Lecture-Slides (1), p.371) rather than the definition of a kinematic controller; and while wheeled robots have high speed/load capacity and path roughness restrictions, these are characteristics/limitations rather than the objective of the kinematic controller itself (Lecture-Slides (1), p.462).  _Evidence:_ Lecture-Slides (1), p.461-462

**25. [Sensors: Laser Range and LiDAR / remember]** Which of the following best describes the characteristic range and technology used by LiDAR sensors?
   A. Short range using acoustic waves
   B. Long range using electromagnetic waves (correct)
   C. Medium range using ultrasonic waves
   D. Large range using radio waves
   _Why:_ LiDAR (Light Detection and Ranging) uses medium range based on laser, pulse, and phase modulation (Lecture-Slides (1), p.479). Laser range sensors utilize the time of flight of electromagnetic signals (Lecture-Slides (1), p.533, p.540). In contrast, RADAR is characterized by long range using radio waves (Lecture-Slides (1), p.479), Sonar uses short range via acoustic waves (Lecture-Slides (1), p.479), and ultrasonic sensors use sound energy (Lecture-Slides (1), p.538).  _Evidence:_ Lecture-Slides (1), p.476-479; Lecture-Slides (1), p.538-541; Lecture-Slides (1), p.531-534

**26. [Sensors: Laser Range and LiDAR / understand]** Which of the following best describes a key difference between the propagation characteristics and typical usage of ultrasonic sensors compared to laser range sensors (LiDAR)?
   A. Ultrasonic sensors are primarily used for long-range detection of metallic targets, whereas LiDAR is suited for short-range acoustic measurements.
   B. The speed of electromagnetic waves used in LiDAR allows for much faster measurement intervals than the speed of sound used in ultrasonic sensors. (correct)
   C. Laser range sensors rely on the propagation speed of sound, while ultrasonic sensors depend on the propagation of electromagnetic waves.
   D. Ultrasonic sensors are more expensive and delicate due to the precision required for nanosecond time-of-flight measurements.
   _Why:_ The correct answer is that electromagnetic signals (used in LiDAR) travel one million times faster than sound (used in ultrasonic sensors), meaning a 3-meter measurement takes approximately 10 ns for a laser sensor compared to 10 ms for an ultrasonic system (Lecture-Slides (1), p.534). Regarding the other options: RADAR is typically used for long-range metallic targets, while LiDAR is medium range (Lecture-Slides (1), p.479); Ultrasonic sensors use sound and LiDAR uses electromagnetic waves, not the other way around (Lecture-Slides (1), p.533); and it is actually laser range sensors that are described as expensive and delicate (Lecture-Slides (1), p.534).  _Evidence:_ Lecture-Slides (1), p.476-479; Lecture-Slides (1), p.531-534

**27. [Map Representation and Topological Decomposition / understand]** In a topological decomposition of a map, how are locations and their connections represented?
   A. Locations are represented by edges and connectivity is represented by nodes
   B. Locations are represented by nodes and connectivity is represented by edges (correct)
   C. Locations are represented by continuous coordinates and connectivity is represented by cells
   D. Locations are represented by high-level features and connectivity is represented by low-level features
   _Why:_ In topological decomposition, a node represents a location and an edge represents the connectivity between those locations (Lecture-Slides (1), p.694). The other options are incorrect because they either swap the roles of nodes and edges, or refer to different map representation concepts like continuous coordinates or feature levels.  _Evidence:_ Lecture-Slides (1), p.694-697

**28. [Map Representation and Topological Decomposition / analyze]** When considering a hybrid map representation that combines topological decomposition with metric information, how are the different environmental scales and their relationships structured?
   A. The map uses nodes to represent specific locations and edges to define distances between those locations. (correct)
   B. The map uses a continuous line-based approach where edges represent orientation ($\theta$) and nodes represent grid cells.
   C. The map relies on high-level features like doors or cars to define the connectivity of a fixed occupancy grid.
   D. The map represents the environment as a single-hypothesis probability distribution across all connected nodes.
   _Why:_ A hybrid representation using topological decomposition and metric information uses a hierarchical structure where nodes represent different environmental scales (such as an image of the Eiffel Tower or a street intersection) and edges represent the distances between them (e.g., Bridge $\rightarrow$ Intersection: $\sim 1\text{ km}$) (Lecture-Slides (1), p.697). The other options are incorrect because: a continuous line-based approach uses $(x, y, \theta)$ for pose but is not the definition of this hybrid structure (Lecture-Slides (1), p.684); high-level features like doors help in modeling but do not define the structure of the hybrid metric/topological scale; and while topological maps can have probability distributions, the specific hybrid structure described in the context of multi-scale decomposition focuses on nodes as entities and edges as distance relationships (Lecture-Slides (1), p.697).  _Evidence:_ Lecture-Slides (1), p.694-697

**29. [Feature Extraction and Object Recognition / remember]** In the context of efficient object or scene recognition within a large database, how is a Vocabulary Tree constructed?
   A. Through geometric verification using RANSAC
   B. Via hierarchical clustering (correct)
   C. By smoothing images with a Gaussian operator
   D. Using 1D histograms of RGB components
   _Why:_ A Vocabulary Tree is built using hierarchical clustering to allow for efficient recognition in databases containing millions of images (Lecture-Slides (1), p.589). Geometric verification (e.g., RANSAC) is used to test for geometric consistency in similar images rather than building the tree (Lecture-Slides (1), p.612). Gaussian operators are mentioned in the context of smoothing images for histogram-based approaches (Lecture-Slides (1), p.613).  _Evidence:_ Lecture-Slides (1), p.587-590

**30. [Feature Extraction and Object Recognition / apply]** A robot is performing place recognition using a 'Bag of Words' approach and encounters two different images that contain the exact same set of visual features but in different spatial arrangements. According to this technique, how will these two images be evaluated?
   A. The images will be identified as a 100% match because the visual vocabulary holds appearance information but discards the spatial relationships between features. (correct)
   B. The images will fail to match because the lack of geometric consistency prevents the visual words from being recognized.
   C. The images will be matched using an Inverted File system that specifically checks for the relative positions of the features.
   D. The images will match if a Gaussian operator is used to smooth the input image to achieve a compact representation.
   _Why:_ The 'Bag of Words' technique relies on a visual vocabulary that represents appearance but discards the spatial relationships between features (Lecture-Slides (1), p.612). Therefore, two images with the same features shuffled around in the image will result in a 100% match (Lecture-Slides (1), p.612). The other options are incorrect because: geometric consistency is not required for the visual words to be recognized in this technique (Lecture-Slides (1), p.612); the Inverted File system is used for efficient lookup in a database rather than checking relative positions (Lecture-Slides (1), p.589); and using a Gaussian operator is part of achieving a compact representation via image histograms, not a requirement for matching features in Bag of Words (Lecture-Slides (1), p.613).  _Evidence:_ Lecture-Slides (1), p.612-615; Lecture-Slides (1), p.587-590; Lecture-Slides (1), p.610-611
