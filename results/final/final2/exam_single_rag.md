# exam_single_rag

**1. [Camera Optics and Light Propagation / remember]** According to the axioms of geometric optics, what occurs when a light ray reaches the border between two homogenous materials?
   A. The light ray is reflected or refracted (correct)
   B. The light ray follows the fastest path
   C. The light ray is transformed into an electric charge
   D. The light ray undergoes wave-particle duality
   _Why:_ According to the axioms of geometric optics, at the border between two homogenous materials, light is either reflected (Fresnel reflection) or refracted (Snell's law) (1- Camera Basics and Light Propagation , p.29). The idea that light follows the fastest path is a characteristic of geometric optics (1- Camera Basics and Light Propagation , p.30), transforming photons into electric charge describes how camera sensor elements function (1- Camera Basics and Light Propagation , p.71), and wave-particle duality is a concept from quantum optics (1- Camera Basics and Light Propagation , p.69).  _Evidence:_ 1- Camera Basics and Light Propagation , p.27-29

**2. [Camera Optics and Light Propagation / apply]** A photographer is working in a very dark environment and notices that the image on the sensor is extremely noisy. To increase the number of photons reaching each pixel to improve intensity without changing the exposure time or aperture size, which setting should they adjust?
   A. Increase the sensitivity of the chip (ISO) (correct)
   B. Decrease the aperture/pinhole size
   C. Reduce the exposure time
   D. Decrease the sensitivity of the chip (ISO)
   _Why:_ The intensity of an image is proportional to the number of photons reaching the sensor pixel. The external light intensity depends on factors including the exposure time, aperture size, and the sensitivity of the chip (ISO). Since the task specifies that exposure time and aperture size must remain unchanged, increasing the ISO (sensitivity) is the only way to increase the recorded photon count/intensity (1- Camera Basics and Light Propagation , p.72). Decreasing aperture size would reduce the number of photons, and decreasing exposure time would also reduce the number of photons reaching the sensor.  _Evidence:_ 1- Camera Basics and Light Propagation , p.70-74

**3. [Sensor Characteristics and Demosaicing / understand]** Which of the following best describes the relationship between sensitivity and cross-sensitivity in a real-world sensor environment?
   A. Sensitivity refers to the ratio of output change to input change, while cross-sensitivity describes the sensor's responsiveness to other environmental parameters like temperature. (correct)
   B. Sensitivity is defined as the smallest detectable change in input, whereas cross-sensitivity represents the deviation from a null reading over time.
   C. Sensitivity measures the speed of the sensor's readings, while cross-sensitivity refers to the dependence of output on the direction of input change.
   D. Sensitivity describes the precision of the measurement, while cross-sensitivity refers to the difference between the measured value and the true value.
   _Why:_ Sensitivity is defined as the ratio of output change to input change (Lecture-Slides (1), p.506). In real-world environments, sensors often exhibit cross-sensitivity, which is the sensitivity to other environmental parameters such as temperature or magnetic fields (Lecture-Slides (1), p.506). The other options are incorrect because: the smallest detectable change is resolution (Lecture-Slides (1), p.475/p.504); deviation from a null reading over time is drift (Lecture-Slides (1), p.475); the speed of readings refers to bandwidth or frequency (Lecture-Slides (1), p.505); dependence on direction of input change is hysteresis (Lecture-Slides (1), p.475); and the difference between measured and true value is error/accuracy (Lecture-Slides (1), p.506).  _Evidence:_ Lecture-Slides (1), p.505-507

**4. [Sensor Characteristics and Demosaicing / analyze]** A researcher is evaluating an ultrasonic sensor for use in an environment where temperature fluctuations are expected to be significant. Based on the characteristics of ultrasonic sensors, how would these temperature changes most likely affect the sensor's performance?
   A. The speed of sound will change, leading to errors in distance calculation. (correct)
   B. The resolution of the sensor will decrease because the frequency range is fixed.
   C. The sensor will exhibit increased hysteresis due to the change in the adiabatic index.
   D. The error will become purely systematic and can be easily modeled without prediction.
   _Why:_ The speed of sound (c) in air is dependent on temperature (T) as shown in the formula c = sqrt(gamma * R * T / M) (Lecture-Slides (1), p.536). Therefore, changes in temperature will alter the speed of sound, which directly impacts the distance calculation (d = c * t/2), leading to measurement errors (Lecture-Slides (1), p.535). The other options are incorrect because: while frequency is typically between 40kHz and 180kHz, temperature change specifically affects the propagation speed (Lecture-Slides (1), p.537); there is no information suggesting temperature causes hysteresis in this context (Lecture-Slides (1), p.475); and random errors are non-deterministic and cannot be predicted even with given sensors (Lecture-Slides (1), p.507).  _Evidence:_ Lecture-Slides (1), p.535-537

**5. [Lens Aberrations and Artifacts / remember]** Which of the following best describes the phenomenon of chromatic aberration in a lens?
   A. The brightness of the image decreases as it moves towards the edges.
   B. Light at different wavelengths is focused with different focal lengths because the index of refraction for glass varies by wavelength. (correct)
   C. Straight lines in the scene appear curved in the resulting image.
   D. Incoming rays striking the lens at an angle to the optical axis cause a combination of spherical aberration and astigmatism.
   _Why:_ Chromatic aberration occurs because the index of refraction for glass varies slightly as a function of wavelength, meaning light at different wavelengths is not projected to the same point (it is focused with a different focal length) (1- Camera Basics and Light Propagation , p.57). The other options describe different phenomena: brightness falling off towards the edges is vignetting (1- Camera Basics and Light Propagation , p.60); curved lines in an image refers to distortion (1- Camera Basics and Light Propagation , p.55); and the combination of spherical aberration and astigmatism due to angled rays is comatic aberration (1- Camera Basics and Light Propagation , p.59).  _Evidence:_ 1- Camera Basics and Light Propagation , p.53-58; 1- Camera Basics and Light Propagation , p.59-63

**6. [Lens Aberrations and Artifacts / apply]** A photographer is observing an image where light rays hitting the lens at an angle to the optical axis are experiencing both astigmatism and spherical aberration. Which specific type of aberration is being observed?
   A. Comatic aberration (correct)
   B. Vignetting
   C. Distortion
   D. Chromatic aberration
   _Why:_ The scenario describes a combination of spherical aberration and astigmatism occurring when rays strike the lens at an angle to the optical axis, which is the definition of comatic aberration (Coma) (1- Camera Basics and Light Propagation , p.59). Vignetting refers to brightness falling off at the edges (1- Camera Basics and Light Propagation , p.60), distortion is a deviation from rectilinear projection (1- Camera Basics and Light Propagation , p.55), and chromatic aberration is caused by wavelength-dependent refraction (1- Camera Basics and Light Propagation , p.57).  _Evidence:_ 1- Camera Basics and Light Propagation , p.53-58; 1- Camera Basics and Light Propagation , p.59-63

**7. [Homogeneous Coordinates and Projective Geometry / understand]** In the context of projective geometry, which of the following best describes how points in the projective plane $\mathbb{P}^2(\mathbb{R})$ are represented using homogeneous coordinates?
   A. As 2-dimensional vectors where the third component is always set to zero.
   B. As 3-dimensional vectors that include all Euclidean plane points $(x, y)$ with $w=1$ and all points at infinity. (correct)
   C. As 3-dimensional vectors representing only the direction of parallel lines without including standard Euclidean points.
   D. As 2-dimensional vectors where the values are transformed into a normalized 3-dimensional form.
   _Why:_ The projective plane $\mathbb{P}^2(\mathbb{R})$ contains all points of the Euclidean plane $\mathbb{R}^2$ (where $x=u/w$ and $y=v/w$ with $w=1$) as well as all points at infinity, excluding the zero vector $(0,0,0)$ (2- Homogeneous Coordinates, p.17). The other options are incorrect because: 2D vectors cannot represent the projective plane $\mathbb{P}^2$; the third component is not necessarily zero; and the system must include standard Euclidean points, not just points at infinity.  _Evidence:_ 2- Homogeneous Coordinates, p.9-13; 2- Homogeneous Coordinates, p.14-18

**8. [Homogeneous Coordinates and Projective Geometry / apply]** A computer vision engineer is processing a 3D scene and needs to convert a point from its homogeneous representation $\begin{bmatrix} 4 \ 8 \ 2 \end{bmatrix}$ back into its Euclidean coordinates in $\mathbb{R}^3$. What are the resulting Euclidean coordinates?
   A. [4, 8, 2]
   B. [2, 4, 1] (correct)
   C. [0.5, 1, 0.25]
   D. [8, 4, 1]
   _Why:_ To convert from homogeneous coordinates to Euclidean coordinates, you must first normalize the vector by setting the $(n+1)$-th dimension (the $w$ component) to 1. For a 4-dimensional homogeneous vector $[u, v, w, s]^T$, the normalized form is $[u/s, v/s, w/s, 1]^T$ (2- Homogeneous Coordinates, p.14). Dividing each component of $\begin{bmatrix} 4 \ 8 \ 2 \ 2 \end{bmatrix}$ by 2 yields $\begin{bmatrix} 2 \ 4 \ 1 \ 1 \ \text{last component set to 1} \end{bmatrix}$, which corresponds to the Euclidean point $[2, 4, 1]$ (2- Homogeneous Coordinates, p.18). The option [4, 8, 2] is incorrect as it is the unnormalized homogeneous vector. The option [0.5, 1, 0.25] is incorrect as it results from dividing by a different factor or applying the transformation in reverse. The option [8, 4, 1] is incorrect because the components were not divided correctly.  _Evidence:_ 2- Homogeneous Coordinates, p.9-13; 2- Homogeneous Coordinates, p.14-18; 2- Homogeneous Coordinates, p.23-28

**9. [Vanishing Points and Infinity in Projection / remember]** In the context of perspective projection and vanishing points, which of the following statements is true regarding parallel lines?
   A. Parallel lines always maintain their parallel relationship after being mapped.
   B. All mapped parallel lines intersect at a single vanishing point. (correct)
   C. Every direction in space is associated with multiple vanishing points.
   D. Parallel lines are only considered to meet if they are not part of an affine transformation.
   _Why:_ In perspective projection, parallel lines may not remain parallel; instead, all mapped parallel lines intersect at a vanishing point, which represents the 'point at infinity' for those lines (2- Homogeneous Coordinates, p.9; 2- Homogeneous Coordinates, p.7). The other options are incorrect because: parallel lines do not necessarily stay parallel in projection (2- Homogeneous Coordinates, p.7), every direction has exactly one vanishing point (2- Homogeneous Coordinates, p.9), and the intersection at a vanishing point is a fundamental property of how these lines are mapped in projective geometry.  _Evidence:_ 2- Homogeneous Coordinates, p.9-13; 2- Homogeneous Coordinates, p.6-8

**10. [Vanishing Points and Infinity in Projection / understand]** In the context of perspective projection using a pinhole camera, how are parallel lines represented in the projected image?
   A. They remain parallel to each other in the projection.
   B. They intersect at a single vanishing point. (correct)
   C. They maintain their original angles from the 3D scene.
   D. They are mapped to different points at infinity.
   _Why:_ In perspective projection (such as with a pinhole camera), parallel lines may not remain parallel; instead, all mapped parallel lines intersect at a single vanishing point, which acts as the 'point at infinity' for those lines (2- Homogeneous Coordinates, p.7, p.8, p.9). The other options are incorrect because: angles between lines change in perspective projection (2- Homogeneous Coordinates, p.6); parallel lines do not stay parallel (2- Homogeneous Coordinates, p.7); and while each direction has one vanishing point, the lines themselves converge at that specific point rather than being mapped to different points at infinity (2- Homogeneous Coordinates, p.9).  _Evidence:_ 2- Homogeneous Coordinates, p.9-13; 2- Homogeneous Coordinates, p.6-8

**11. [2D/3D Transformations and Matrices / apply]** A computer vision engineer is designing a sequence of transformations for a 3D robotic arm. The task requires combining a rotation around the X-axis by $\omega$, followed by a rotation around the Y-axis by $\phi$, and finally a rotation around the Z-axis by $\kappa$. Which matrix represents the resulting total rotation?
   A. $R^{3D}(\omega, \phi, \kappa) = R_x^{3D}(\omega) R_y^{3D}(\phi) R_z^{3D}(\kappa)$
   B. $R^{3D}(\omega, \phi, \kappa) = R_z^{3D}(\kappa) R_x^{3D}(\phi) R_y^{3D}(\omega)$
   C. $R^{3D}(\omega, \phi, \kappa) = R_z^{3D}(\kappa) R_y^{3D}(\phi) R_x^{3D}(\omega)$ (correct)
   D. $R^{3D}(\omega, \phi, \kappa) = R_y^{3D}(\phi) R_z^{3D}(\kappa) R_x^{3D}(\omega)$
   _Why:_ The total rotation matrix is obtained by the product of individual axis rotation matrices applied in sequence. According to the documentation, the combined 3D rotation matrix for X, Y, and Z axes is $R^{3D}(\omega, \phi, \kappa) = R_z^{3D}(\kappa) R_y^{3D}(\phi) R_x^{3D}(\omega)$ (2- Homogeneous Coordinates, p.28).  _Evidence:_ 2- Homogeneous Coordinates, p.23-28; 2- Homogeneous Coordinates, p.29-32; 2- Homogeneous Coordinates, p.33-35

**12. [2D/3D Transformations and Matrices / analyze]** A computer vision engineer is analyzing a series of 3D transformations. If an affine transformation is modified by adding exactly three additional parameters to its existing set, which property of the resulting transformation will most likely change?
   A. The preservation of parallel lines
   B. The preservation of angles (correct)
   C. The maintenance of scale
   D. The number of translation components
   _Why:_ An affine transformation in 3D is characterized by 12 parameters (3 translation, 3 rotation, 3 scale, and 3 shear) and preserves parallel lines but not necessarily angles (2- Homogeneous Coordinates, p.30). A projective transformation introduces 3 additional parameters (totaling 15) which are specifically responsible for the fact that parallel lines may no longer remain parallel (2- Homogeneous Coordinates, p.31). Therefore, adding these 3 parameters to an affine transformation results in a projective transformation where the 'angle-preserving' property of the similarity/affine hierarchy is lost as it transitions toward a more general mapping.  _Evidence:_ 2- Homogeneous Coordinates, p.29-32; 2- Homogeneous Coordinates, p.33-35

**13. [Camera Calibration: Intrinsics and Extrinsics / understand]** What distinguishes a metric camera from a standard calibrated camera?
   A. The intrinsic parameters are unknown
   B. The intrinsic parameters are known and do not change (correct)
   C. The extrinsic parameters are unknown
   D. The intrinsics are known but include non-linear distortions
   _Why:_ A camera is considered calibrated if its intrinsic parameters are known (3- Camera Parameters Extrinsics and Intrinsic, p.70). However, it is specifically called a metric camera if the intrinsic parameters are both known and do not change (3- Camera Parameters Extrinsics and Intrinsic, p.70).  _Evidence:_ 3- Camera Parameters Extrinsics and Intrinsic, p.69-70

**14. [Camera Calibration: Intrinsics and Extrinsics / apply]** A researcher is analyzing a camera model where the calibration matrix includes scaling factor $c$, skew $s$, and the principal point coordinates $(x_H, y_H)$. If the total number of parameters for this specific camera type is 11, which camera classification does this represent?
   A. affine camera (correct)
   B. Euclidian camera
   C. ideal camera
   D. unit camera
   _Why:_ The researcher's camera includes $c$, $s$, and $(x_H, y_H)$, which matches the structure of an affine camera matrix $\begin{bmatrix} c & cs & x_H \ 0 & c(1+m) & y_H \ 0 & 0 & 1 \ \end{bmatrix}$ (3- Camera Parameters Extrinsics and Intrinsic, p.69). The problem states the total number of parameters is 11, which specifically identifies the affine camera ($6+5=11$) (3- Camera Parameters Extrinics and Intrinsic, p.69). An ideal camera has only 7 parameters (3- Camera Parameters Extrinsics and Intrinsic, p.69), a Euclidian camera has 9 parameters (3- Camera Parameters Extrinsics and Intrinsic, p.69), and a unit camera has 6 parameters (3- Camera Parameters Extrinsics and Intrinsic, p.69).  _Evidence:_ 3- Camera Parameters Extrinsics and Intrinsic, p.69-70

**15. [Camera Calibration: Intrinsics and Extrinsics / analyze]** A researcher is examining a camera model where the intrinsic parameters include a scaling factor $c$, skew $s$, and principal point coordinates $(x_H, y_H)$, but the model specifically excludes any distortion coefficients. Based on the classification of camera models, which of the following best describes this camera?
   A. An ideal camera
   B. A Euclidian camera (correct)
   C. An affine camera
   D. A general camera
   _Why:_ The researcher's camera includes $c$, $s$, and $(x_H, y_H)$, which matches the parameters for an affine or Euclidian model. However, the prompt specifies that it excludes distortion coefficients. According to the classification, a Euclidian camera includes $c$, $x_H, y_H$, and $m, s$ but explicitly 'excludes distortion' (3- Camera Parameters Extrinsics and Intrinsic, p.68). An affine camera is described as excluding $c$ and $x_H, y_H$ (3- Camera Parameters Extrinsics and Intrinsic, p.68), and an ideal camera includes the scaling/skew factors but the parameters listed in the provided matrices for 'ideal' only include $c$ (3- Camera Parameters Extrinsics and Intrinsic, p.69). A general camera would include distortion coefficients $q_1, q_2, \text{etc.}$ (3- Camera Parameters Extrinsics and Intrinsic, p.68).  _Evidence:_ 3- Camera Parameters Extrinsics and Intrinsic, p.69-70

**16. [Pinhole Model and Projection Mapping / remember]** In the pinhole camera model, what is the relationship between the camera center and the image plane?
   A. The camera center is the intersection point of the rays passing through the back wall.
   B. The distance between the camera center and the image plane is the camera constant. (correct)
   C. The camera center is located at the origin of the sensor coordinate system.
   D. The camera center is the point where parallel lines converge on the horizon.
   _Why:_ According to the pinhole camera model, the distance between the camera center and the image plane (the back wall) is defined as the camera constant (2- Homogeneous Coordinates, p.4). The camera center being the intersection of rays refers to its location, but the specific definition of the 'camera constant' is this distance (2- Homogeneous Coordinates, p.4, 3- Camera Parameters Extrinsics and Intrinsic, p.21/p.23). The idea that parallel lines converge at a point describes a vanishing point, not the relationship between the center and the plane (2- Homogeneous Coordinates, p.7).  _Evidence:_ 2- Homogeneous Coordinates, p.1-5; 3- Camera Parameters Extrinsics and Intrinsic, p.19-25

**17. [Pinhole Model and Projection Mapping / apply]** A researcher is observing a 3D scene through a pinhole camera. They notice that as an object moves significantly further away from the camera center along the optical axis, its projected size on the image plane changes. Based on the properties of the pinhole camera model, how will this movement affect the observed geometry?
   A. The angles between lines in the scene will remain unchanged in the projection
   B. The size of the object will be inversely proportional to its distance from the camera (correct)
   C. Straight lines in the 3D world will be mapped to curved lines on the image plane
   D. Parallel lines in the 3D world are guaranteed to remain parallel in the projection
   _Why:_ The pinhole camera model is not length-preserving; specifically, the size of objects is inversely proportional to their distance from the camera (2- Homogeneous Coordinates, p.6). The other options are incorrect because: angles between lines change (2- Homogeneous Coordinates, p.6); straight lines are mapped to straight lines (2- Homogeneous Coordinates, p.6); and parallel lines may not remain parallel in perspective projection (2- Homogeneous Coordinates, p.7).  _Evidence:_ 2- Homogeneous Coordinates, p.1-5; 2- Homogeneous Coordinates, p.6-8

**18. [Robotic Kinematics and DH Parameters / understand]** In the context of Denavit-Hartenberg (DH) parameterization for a robotic manipulator, which of the following correctly describes how joint types determine variable parameters?
   A. A prismatic joint is characterized by a variable joint angle $\theta_i$.
   B. A revolute joint is characterized by a variable link offset $d_i$.
   C. A prismatic joint is characterized by a variable link offset $d_i$. (correct)
   D. A revolute joint is characterized by a variable link length $a_i$.
   _Why:_ According to the DH parameterization rules, the type of joint determines which parameter is variable: for a prismatic joint, the link offset $d_i$ is the variable parameter, whereas for a revolute joint, the joint angle $\theta_i$ is the variable parameter (Lecture-Slides (1), p.143).  _Evidence:_ Lecture-Slides (1), p.142-143

**19. [Robotic Kinematics and DH Parameters / apply]** A robotic manipulator is being modeled using the Denavit-Hartenberg convention. The fourth joint in the chain is a prismatic joint where the translation occurs along the $x_2$ axis, and its DH parameter table shows $d_4 = q_4$ and $\theta_4 = 0$. Based on the principles of DH parameterization for this specific joint, which parameter is variable?
   A. the link length $a_4$
   B. the link twist $\alpha_4$
   C. the link offset $d_4$ (correct)
   D. the joint angle $\theta_4$
   _Why:_ In Denavit-Hartenberg parameterization, the type of joint determines which parameter is variable. For a prismatic joint, the link offset ($d_i$) is the variable parameter (Lecture-Slides (1), p.143). In this specific example, the table provides $d_4 = q_4$, indicating that $q_4$ is the variable translation along the axis (Lecture-Slides (1), p.170). The other parameters ($a_4=0, \alpha_4=0, \theta_4=0$) are constants for this joint.  _Evidence:_ Lecture-Slides (1), p.142-143; Lecture-Slides (1), p.170-171

**20. [Robotic Kinematics and DH Parameters / analyze]** Consider a robotic manipulator where the fourth joint is defined as a prismatic joint with translation occurring along the $x_2$ axis. If you are analyzing the Denavit-Hartenberg parameter table for this manipulator and find that $d_4 = q_4$ and $\theta_4 = 0$, which of the following conclusions can be drawn regarding the kinematic structure?
   A. The joint variable $q_4$ represents a change in the link offset ($d_i$) rather than a change in the joint angle ($\theta_i$). (correct)
   B. The joint variable $q_4$ represents a rotation around the $z$-axis of the previous frame.
   C. The joint type is revolute because the parameter $d_4$ is explicitly defined by a variable.
   D. The link twist $\alpha_4$ must be non-zero to allow for translation along the $x_2$ axis.
   _Why:_ In Denavit-Hartenberg parameterization, the type of joint determines which parameter is variable. For a prismatic joint, the link offset ($d_i$) is the variable parameter (Lecture-Slides (1), p.143). In the specific case provided, $d_4 = q_4$ and $\theta_4 = 0$, which confirms that the translation $q_4$ affects the offset $d_4$. The other options are incorrect because: a rotation around the z-axis would imply a variable $\theta_i$ (revolute joint) (Lecture-Slides (1), p.143); a prismatic joint is defined by a variable $d_i$, not $\theta_i$ (Lecture-Slides (1), p.143); and the link twist ($\alpha_i$) is a link parameter, not a joint parameter that determines if translation occurs (Lecture-Slides (1), p.142).  _Evidence:_ Lecture-Slides (1), p.142-143

**21. [Jacobians and Differential Motion / apply]** A robot manipulator has a basic Jacobian $J_0(q)$ that relates generalized velocities $\dot{q}$ to the linear velocity $v$ and angular velocity $\omega$. If you need to find the Jacobian for a specific point $P$ whose velocity is given by $\dot{x}_P = E_P \text<0x9D> v$, which of the following correctly describes the resulting Jacobian $J_{X_P}$?
   A. The Jacobian $J_{X_P}$ is equal to the product $E_P \text<0x9D> J_v$ (correct)
   B. The Jacobian $J_{X_P}$ is equal to the sum $E_P + J_v$
   C. The Jacobian $J_{X_P}$ is equal to the inverse $(E_P \text<0x9D> J_v)^{-1}$
   D. The Jacobian $J_{X_P}$ is equal to the difference $E_P - J_v$
   _Why:_ According to the principles of differential kinematics, if the velocity of a point $P$ is related to the linear velocity $v$ by a transformation matrix $E_P$ (i.e., $\dot{x}_P = E_P \cdot v$), and the linear velocity is related to the generalized velocities by $v = J_v\dot{q}$, then substituting the latter into the former yields $\dot{x}_P = (E_P \cdot J_v)\dot{q}$. Therefore, the Jacobian for the point $X_P$ is $J_{X_P} = E_P \cdot J_v$ (Lecture-Slides (1), p.203).  _Evidence:_ Lecture-Slides (1), p.203-204

**22. [Jacobians and Differential Motion / analyze]** A roboticist is analyzing a 6-DOF manipulator where the operational space velocity is defined by a representation $x$ that includes both position and rotation. If the system's basic Jacobian $J_0(q)$ relates $\dot{q}$ to linear velocity $v$ and angular velocity $\omega$, how would the transformation of this Jacobian be structured if the velocities are expressed through an error/transformation matrix $E(x)$?
   A. The resulting Jacobian is a simple sum of the transformation matrix and the base Jacobian.
   B. The resulting Jacobian is obtained by the product of the error/transformation matrix $E(x)$ and the base Jacobian $J_0(q)$. (correct)
   C. The resulting Jacobian is the inverse of the product between $E(x)$ and $J_0(q)$.
   D. The resulting Jacobian is calculated by multiplying the transformation matrix $E(x)$ by the transpose of $J_0(q)$.
   _Why:_ According to the principles of Jacobian decomposition, if a representation $x$ is used where $\dot{x} = J_x(q)\dot{q}$, the Jacobian $J_x(q)$ can be expressed as the product of an error/transformation matrix $E(x)$ and a base Jacobian $J_0(q)$, represented by the formula $J_x(q) = E(x)J_0(q)$ (Lecture-Slides (1), p.208).  _Evidence:_ Lecture-Slides (1), p.208-209

**23. [Robot Motion Planning and Control / understand]** In the functional architecture of an autonomous wheeled mobile robot, what is the correct sequence of data flow from environmental perception to physical movement?
   A. The Environment Model moves from Perception to Localization, then Position flows to Cognition, which outputs a Path to Motion Control for execution. (correct)
   B. The Global Map moves from Perception to Localization, then the Path flows to Cognition, which outputs Position to Motion Control.
   C. The Local Map moves from Localization to Perception, then Position flows to Cognition, which outputs a Path to Motion Control.
   D. The Environment Model moves from Localization to Perception, then the Path flows to Cognition, which outputs Position to Motion Control.
   _Why:_ According to the functional architecture for autonomous mobile robots, the Perception module receives input from the Real World Environment and outputs an Environment Model / Local Map to the Localization module. The Localization module then outputs 'Position' / Global Map to the Cognition module. Finally, the Cognition module outputs a Path to the Motion Control module, which represents physical action/movement in the environment (Lecture-Slides (1), p.461).  _Evidence:_ Lecture-Slides (1), p.461-462

**24. [Robot Motion Planning and Control / apply]** An engineer is designing a kinematic controller for a wheeled mobile robot that must follow a specific trajectory. If the controller is successfully following the required position and velocity profiles over time, which of the following best describes the nature of the system's control task and its underlying characteristics?
   A. The controller manages a holonomic system where the dynamics are explicitly considered to ensure smooth motion.
   B. The controller intends to follow trajectories defined by position or velocity as functions of time within a MIMO, non-holonomic system. (correct)
   C. The controller focuses on minimizing energy while ignoring the fact that the robot is a multi-input multi-output (MIMO) system.
   D. The controller simplifies the task by treating the robot as a single-input single-output (SISO) system with holonomic constraints.
   _Why:_ The objective of a kinematic controller is to follow a trajectory described by position and/or velocity profiles as a function of time. Furthermore, mobile robots are typically non-holonomic and MIMO (Multi-Input Multi-Output) systems (Lecture-Slides (1), p.462). The other options are incorrect because: the system is typically non-holonomic (not holonomic), most controllers do not consider dynamics (Lecture-Slides (1), p.462), and it is a MIMO system, not SISO.  _Evidence:_ Lecture-Slides (1), p.461-462

**25. [Sensors: Laser Range and LiDAR / remember]** Which of the following correctly characterizes the fundamental difference between the propagation speeds used by ultrasonic sensors and laser range sensors?
   A. Electromagnetic signals travel one million times faster than the speed of sound. (correct)
   B. The propagation speed of electromagnetic signals is 0.3 m/ms, while sound travels at 0.3 m/ns.
   C. Ultrasonic sensors use electromagnetic waves, whereas laser range sensors rely on acoustic waves.
   D. The speed of sound is significantly higher than the speed of electromagnetic wave propagation.
   _Why:_ The correct answer is that electromagnetic signals (used by laser range sensors) travel one million times faster than sound (used by ultrasonic sensors) (Lecture-Slides (1), p.534). The other options are incorrect because: the speed of sound is 0.3 m/ms and electromagnetic signals are 0.3 m/ns, which is the inverse of what was stated (Lecture-Slides (1), p.534); ultrasonic sensors use acoustic waves and laser range sensors use electromagnetic waves (Lecture-Slides (1), p.533); and sound travels much slower than electromagnetic waves (Lecture-Slides (1), p.534).  _Evidence:_ Lecture-Slides (1), p.531-534

**26. [Sensors: Laser Range and LiDAR / understand]** When comparing the operational characteristics of ultrasonic sensors and laser range sensors (LiDAR) based on their use of time-of-flight, which of the following is true regarding their signal propagation?
   A. Laser range sensors rely on the propagation of electromagnetic waves, which travel much faster than the acoustic waves used by ultrasonic sensors. (correct)
   B. Ultrasonic sensors utilize electromagnetic signals that allow for a significantly higher update frequency compared to laser systems.
   C. The speed of sound in ultrasonic sensors is approximately one million times faster than the speed of electromagnetic signals in LiDAR.
   D. Laser range sensors are primarily limited by the slow propagation speed of light, making them less suitable for high-speed obstacle avoidance than sonar.
   _Why:_ The correct answer is that laser range sensors use electromagnetic waves, which travel much faster than the acoustic waves used by ultrasonic sensors. According to the lecture slides, electromagnetic signals travel one million times faster than sound (0.3 m/ns for electromagnetic vs 0.3 m/ms for sound) (Lecture-Slides (1), p.534). The other options are incorrect because: ultrasonic sensors use acoustic waves, not electromagnetic ones (Lecture-Slides (1)); the speed of electromagnetic signals is much higher than sound, not lower (Lecture-Slides (1), p.534); and the fast propagation of light actually allows for much faster measurement times (e.g., 10 ns for 3m) compared to sound (e.g., 10 ms for 3m), which is a key characteristic of laser range sensors (Lecture-Slides (1), p.534).  _Evidence:_ Lecture-Slides (1), p.531-534; Lecture-Slides (1), p.546-548

**27. [Map Representation and Topological Decomposition / understand]** In a topological decomposition map representation, what do the nodes and edges represent?
   A. Nodes represent connectivity and edges represent location
   B. Nodes represent location and edges represent connectivity (correct)
   C. Nodes represent metric distance and edges represent spatial area
   D. Nodes represent obstacles and edges represent free space
   _Why:_ In topological decomposition, the map is represented as a graph where nodes signify specific locations and edges signify the connectivity between those locations (Lecture-Slides (1), p.694).  _Evidence:_ Lecture-Slides (1), p.694-697

**28. [Map Representation and Topological Decomposition / analyze]** A robot is navigating an environment using a hybrid map representation that combines topological decomposition with metric information. If the system identifies an 'Intersection' node connected to a 'Building' node via an edge representing approximately 200 m, what is the most accurate analysis of how this specific mapping approach handles environmental data?
   A. It uses high-level features like buildings to reduce data volume and ambiguity while using edges to represent spatial distances. (correct)
   B. It relies on low-level geometric features such as lines to ensure all spatial information is preserved without ambiguity.
   C. It utilizes a continuous metric representation $(x, y, \theta)$ for every node connection to ensure precise coordinate tracking across the entire map.
   D. It implements a fixed cell decomposition where each node represents a specific occupancy grid cell value.
   _Why:_ The hybrid representation uses topological decomposition (nodes and edges) combined with metric information. According to the slides, high-level features (such as a building or an intersection) provide low volume of data and high distinctiveness with few/no ambiguities (Lecture-Slides (1), p.688). The edge in the provided example specifically contains a metric value (e.g., 200 m) connecting the nodes (Lecture-Slides (1), p.697). Using low-level features (like lines) would result in higher data volume and potential ambiguities (Lecture-Slides (1), p.688), and continuous metric representations $(x, y, \theta)$ are a different type of representation than the topological/metric hybrid described (Lecture-Slides (1), p.688). Fixed cell decomposition refers to occupancy grids, not the structural definition of the hybrid topological edges (Lecture-Slides (1), p.693).  _Evidence:_ Lecture-Slides (1), p.688-693

**29. [Feature Extraction and Object Recognition / remember]** In the context of efficient object or scene recognition using hierarchical clustering, how is the Inverted File system used in conjunction with a Vocabulary Tree?
   A. Each node in the tree is associated with a list of images that contain an instance of that node (correct)
   B. The system uses the divergence of histograms to match nodes in the tree to database images
   C. The tree structure is used to calculate geometric consistency between different image patches
   D. The Inverted File system maps high-dimensional descriptors from an image directly into a 1D histogram
   _Why:_ According to the lecture slides regarding efficient place/object recognition, when building a Vocabulary Tree via hierarchical clustering, the Inverted File system is used such that each node in the tree is associated with a list of images containing an instance of this node (Lecture-Slides (1), p.589). The other options are incorrect because: histogram divergence is a criterion for image similarity in different approaches (Lecture-Slides (1), p.613); geometric consistency/verification is used to test the k most similar images rather than being the definition of the Inverted File system (Lecture-Slides (1), p.612); and descriptors are mapped from keypoints to a descriptor space, not directly into 1D histograms (Lecture-Slides (1), p.590).  _Evidence:_ Lecture-Slides (1), p.587-590

**30. [Feature Extraction and Object Recognition / apply]** An engineer is developing an object recognition system that uses a 'Bag of Words' approach. If they are presented with two different images that contain the exact same set of visual features but in completely different spatial arrangements, how will the visual vocabulary technique rank their similarity?
   A. The system will recognize them as a 100% match because the technique discards spatial relationships. (correct)
   B. The system will identify a mismatch because it relies on geometric verification like RANSAC.
   C. The system will report low similarity because the different arrangements change the feature histograms.
   D. The system will only find a match if the features are transformed into the same Descriptor Space.
   _Why:_ According to the lecture slides, the visual vocabulary approach holds appearance information but discards the spatial relationships between features. Consequently, two images with the same features that have been shuffled around will result in a 100% match (Lecture-Slides (1), p.612). The other options are incorrect because: geometric verification like RANSAC is used as an additional step to fix this specific limitation, not as part of the basic visual vocabulary technique (Lecture-Slides (1), p.612); feature histograms refer to a different approach involving RGB/HSL components rather than the Bag of Words feature matching described (Lecture-Slides (1), p.613); and while features are mapped to a Descriptor Space, the similarity score in this context is driven by the presence of the words themselves regardless of their spatial layout (Lecture-Slides (1), p.590).  _Evidence:_ Lecture-Slides (1), p.612-615
