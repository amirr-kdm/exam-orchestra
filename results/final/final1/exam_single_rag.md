# exam_single_rag

**1. [Camera Sensor & Light Properties / remember]** In the context of digital imaging, how is light intensity defined in relation to the camera sensor?
   A. Intensity is proportional to the number of photons reaching the sensor pixel. (correct)
   B. Intensity is determined solely by the reflectivity of the material.
   C. Intensity is a measure of the wavelength of incoming light particles.
   D. Intensity is equal to the amount of light reflected from the scene regardless of the sensor.
   _Why:_ The correct answer is that intensity is proportional to the number of photons reaching the sensor pixel (1- Camera Basics and Light Propagation , p.71). The other options are incorrect because: reflectivity affects light intensity but does not define it (1- Camera Basics and Light Propagation , p.75); intensity is related to photon count rather than just wavelength (1- Camera Basics and Light Propagation , p.70); and the amount of light reflected from a scene is only one component of external intensity, while camera intensity also depends on exposure time, aperture, and sensitivity (1- Camera Basics and Light Propagation , p.72).  _Evidence:_ 1- Camera Basics and Light Propagation , p.70-74; 1- Camera Basics and Light Propagation , p.75-81

**2. [Image Formation & Artifacts / understand]** What is a primary consequence of the demosaicing process when interpolating missing color values?
   A. The creation of moiré patterns or color fringing around edges (correct)
   B. The reduction of blur by blocking unnecessary light rays
   C. The transformation of 3D world coordinates into 2D pixel coordinates
   D. The acceleration of light propagation through different materials
   _Why:_ Demosaicing involves interpolating missing color values to obtain RGB values for all pixels, but this process leads to errors, which typically occur around edges and can manifest as visible color artifacts like moiré patterns or color fringing (1- Camera Basics and Light Propagation , p.15; 1- Camera Basics and Light Propagation , p.16; 1- Camera Basics and Light Propagation , p.18). The other options are incorrect because reducing blur via blocking rays describes a pinhole camera/aperture (1- Camera Basics and Light Propagation , p.32), the mapping of coordinates is a separate geometric transformation process (3- Camera Parameters Extrinsics and Intrinsic, p.2-p.3), and light speed is determined by the material's index of refraction, not demosaicing (1- Camera Basics and Light Propagation , p.30).  _Evidence:_ 1- Camera Basics and Light Propagation , p.15-17; 1- Camera Basics and Light Propagation , p.18-19; 1- Camera Basics and Light Propagation , p.30-34; 3- Camera Parameters Extrinsics and Intrinsic, p.1-7

**3. [Image Formation & Artifacts / apply]** An engineer is analyzing an image where visible color artifacts and blurring are present around the edges of high-contrast structures, such as windows or building sides. Which of the following processes is most likely responsible for these specific errors?
   A. The use of a pinhole aperture to block light rays
   B. The interpolation of missing color values during demosaicing (correct)
   C. The transformation from world coordinates to camera coordinates
   D. The mechanical movement of the shutter blades
   _Why:_ Errors in an image that specifically manifest as color artifacts or blurring around edges are typical consequences of the demosaicing process, which involves interpolating missing color values to obtain RGB values for all pixels (1- Camera Basics and Light Propagation , p.15; 1- Camera Basics and Light Propagation , p.16). The other options describe different camera functions: a pinhole aperture is used to reduce blurring in a simple camera model (1- Camera Basics and Light Propagation , p.32), coordinate transformations map points between different systems (3- Camera Parameters Extrinsic and Intrinsic, p.6), and shutter blades are part of the mechanical assembly that controls light exposure (1- Camera Basics and Light Propagation , p.19).  _Evidence:_ 1- Camera Basics and Light Propagation , p.15-17; 1- Camera Basics and Light Propagation , p.30-34; 3- Camera Parameters Extrinsics and Intrinsic, p.1-7; 1- Camera Basics and Light Propagation , p.18-19

**4. [Pinhole Camera Model & Optics / remember]** Which of the following is one of the three fundamental assumptions made in the pinhole camera model?
   A. All image points lie on a plane (correct)
   B. The lens must be larger than the aperture
   C. Light travels at different speeds through all materials
   D. The aperture must be large to ensure sharpness
   _Why:_ The pinhole camera model relies on three specific assumptions: 1) All rays from an object point intersect in a single point, 2) All image points lie on a plane, and 3) The ray from the object point to the image point is a straight line (1- Camera Basics and Light Propagation , p.41). The idea that a lens must be larger than an aperture or that a large aperture ensures sharpness is incorrect; in fact, a small hole provides a sharper image but requires longer exposure (1- Camera Basics and Light Propagation , p.37). While light does travel at different speeds in different materials (1- Camera Basics and Light Propagation , p.30), this is a principle of geometric optics rather than one of the three specific assumptions of the pinhole camera model.  _Evidence:_ 1- Camera Basics and Light Propagation , p.39-42; 1- Camera Basics and Light Propagation , p.30-34; 1- Camera Basics and Light Propagation , p.35-38

**5. [Pinhole Camera Model & Optics / analyze]** When using a lens to approximate a pinhole camera, what is the primary consequence of allowing light rays to pass further away from the center of the lens?
   A. The image scale will deviate from the expected geometric projection.
   B. The amount of usable light reaching the sensor will decrease.
   C. The error in the approximation of the pinhole model will increase. (correct)
   D. The exposure time required for a clear image will significantly increase.
   _Why:_ According to the provided material, while a lens approximates a pinhole, the further away a beam passes from the center of the lens, the larger the error in this approximation (1- Camera Basics and Light Propagation, p.39). The other options are incorrect because: using an aperture to limit error is actually a trade-off with usable light (p.39), not a consequence of passing far from the center; passing further from the center does not inherently decrease light (it is the reduction of the opening/apuiture that decreases light, p.32); and while large holes can cause blurriness (p.37), the specific relationship between the beam's distance from the center and the model error is a matter of approximation accuracy.  _Evidence:_ 1- Camera Basics and Light Propagation , p.39-42

**6. [Light Propagation Models / remember]** Which of the following are the three models used in physics to describe light propagation?
   A. Geometric/ray optics, wave optics based on Maxwell’s equations, and particle/quantum optics based on the wave–particle duality (correct)
   B. Pinhole camera model, thin lens approximation, and aperture-based modeling
   C. Refractive index, wavelength-dependent frequency, and light speed in vacuum
   D. Fresnel reflection, Snell's law, and reversible optical paths
   _Why:_ The three models used to describe light propagation in physics are geometric or ray optics, wave optics based on Maxwell’s equations, and particle/quantum optics based on the wave–particle duality (1- Camera Basics and Light Propagation , p.27). The other options refer to different concepts: refraction and reflection are axioms of geometric optics (1- Camera Basics and Light Propagation , p.29), while the pinhole model and aperture are related to camera approximations (1- Camera Basics and $\dots$, p.39; 1- Camera Basics and $\dots$, p.42).  _Evidence:_ 1- Camera Basics and Light Propagation , p.27-29

**7. [Homogeneous Coordinates Conversion / apply]** A point is represented in 3D homogeneous coordinates by the vector $\mathbf{X} = [10, -20, 30, 5]^T$. What are the corresponding Euclidean coordinates for this point?
   A. [10, -20, 30]
   B. [2, -4, 6] (correct)
   C. [10/5, -20/5, 30/5]
   D. [5, 5, 5]
   _Why:_ To convert from 3D homogeneous coordinates $[U, V, W, T]^T$ to Euclidean coordinates, one must divide the components $U, V,$ and $W$ by the fourth component $T$, resulting in the vector $[U/T, V/T, W/T]^T$ (2- Homogeneous Coordinates, p.20). In this case, dividing each of the first three components by 5 yields $[10/5, -20/5, 30/5]^T$, which simplifies to $[2, -4, 6]^T$. The option [10, -20, 30] is incorrect because it is not normalized (2- Homogeneous Coordinates, p.20). The option [10/5, -20/5, 30/5] represents the correct intermediate step of normalization but does not provide the final simplified Euclidean coordinates requested. The option [5, 5, 5] is mathematically unrelated to the transformation formula.  _Evidence:_ 2- Homogeneous Coordinates, p.19-20

**8. [Homogeneous Coordinates Conversion / analyze]** Consider a 4-dimensional homogeneous vector $\mathbf{X} = [U, V, W, T]^T$ used to represent a point in 3D space. If we perform a transformation to express this same point in its Euclidean representation, which of the following best describes the necessary mathematical procedure and the resulting dimensionality?
   A. The vector is normalized by dividing $U, V,$ and $W$ by $T$, resulting in a 3-dimensional vector $[U/T, V/T, W/T]^T$. (correct)
   B. The vector is projected by setting the fourth component $T$ to $1$, resulting in a 4-dimensional vector $[U, V, W, 1]^T$.
   C. The components $U, V,$ and $W$ are divided by $T$, but the final Euclidean vector remains 4-dimensional as $[U/T, V/T, W/T, 1]^T$.
   D. The components of the vector are scaled such that the fourth component becomes $0$, resulting in a 3-dimensional vector $[U, V, W]^T$.
   _Why:_ To convert from homogeneous coordinates to Euclidean coordinates for a 3D point, one must first normalize the vector by dividing the first three components ($U, V,$ and $W$) by the fourth component ($T$), which creates an equivalent vector where the fourth component is $1$. The final step of the transformation/projection maps this to a 3-element Euclidean vector $[U/T, V/T, W/T]^T$ (2- Homogeneous Coordinates, p.20).  _Evidence:_ 2- Homogeneous Coordinates, p.19-20

**9. [Projective Geometry & Vanishing Points / understand]** In the context of perspective projection and vanishing points, which of the following statements accurately describes how parallel lines are treated?
   A. Parallel lines always maintain their distance from one another in the projected image.
   B. All mapped parallel lines intersect at a single vanishing point. (correct)
   C. The direction of a line determines its unique intersection with all other non-parallel lines.
   D. Parallel lines in 3D space remain parallel after undergoing projective transformation.
   _Why:_ In perspective projection, parallel lines are no longer parallel; instead, all mapped parallel lines intersect at a specific point known as the vanishing point (2- Homogeneous Coordinates, p.9). The vanishing point can be thought of as the 'point at infinity' for those parallel lines (2- Homogeneous Coordinates, p.9). The other options are incorrect because: projective transformations do not preserve parallelism (2- Homogeneous Coordinates, p.7); a direction determines a vanishing point, but it does not mean every line intersects every other non-parallel line (2- Homogeneous Coordinates, p.9); and the pinhole camera model is specifically not length-preserving or angle-preserving (2- Homogeneous Coordinates, p.6).  _Evidence:_ 2- Homogeneous Coordinates, p.9-13; 2- Homogeneous Coordinates, p.6-8

**10. [Projective Geometry & Vanishing Points / apply]** An observer is viewing a set of railroad tracks receding into the distance. According to the principles of perspective projection in a pinhole camera model, what will happen to the appearance of the parallel rails as they move toward the horizon?
   A. The angles between the rails will remain constant throughout the image.
   B. The rails will appear to converge at a single vanishing point. (correct)
   C. The size of the rails will increase proportionally with their distance from the observer.
   D. The rails will maintain their parallel relationship in the projected 2D image.
   _Why:_ In a pinhole camera model, while straight lines are preserved, parallel lines do not remain parallel; instead, they appear to converge at a vanishing point (the 'point at infinity') as they recede into the distance (2- Homogeneous Coordinates, p.6, p.7, p.8, p.59). The angles between lines change during projection (2- Homogeneous Coordinates, p.6), and the size of objects is inversely proportional to their distance, meaning they appear smaller rather than larger as they move away (2- Homogeneous Coordinates, p.6).  _Evidence:_ 2- Homogeneous Coordinates, p.6-8; 2- Homogeneous Coordinates, p.23-28; 2- Homogeneous Coordinates, p.58-60

**11. [2D Transformations & Line Equations / apply]** A researcher is applying a 3D transformation to a set of object coordinates that includes both rotation and translation. Based on the degrees of freedom (d.o.f.) for such a transformation, how many parameters are required to fully define this rigid body transformation?
   A. 3 parameters
   B. 6 parameters (correct)
   C. 7 parameters
   D. 12 parameters
   _Why:_ A rigid body transformation in 3D is defined by 6 parameters, consisting of 3 translation parameters and 3 rotation parameters (2- Homogeneous Coordinates, p.29). 3 parameters describe only rotation (2- Homogeneous Coordinates, p.29), 7 parameters describe a similarity transformation which includes scale (2- Homogeneous Coordinates, p.30), and 12 parameters describe an affine transformation which includes scale and sheer (2- Homogeneous Coordinates, p.30).  _Evidence:_ 2- Homogeneous Coordinates, p.29-32

**12. [2D Transformations & Line Equations / analyze]** A computer vision engineer is designing a system to transform 3D object coordinates into a new coordinate frame that preserves the property that parallel lines remain parallel, but does not necessarily preserve angles. Which of the following best describes the complexity and characteristics of this transformation?
   A. It is an affine transformation requiring 12 parameters, including translation, rotation, scale, and shear. (correct)
   B. It is a similarity transformation requiring 7 parameters, including translation, rotation, and scale.
   C. It is a projective transformation requiring 15 parameters, which allows parallel lines to intersect at a vanishing point.
   D. It is a rigid body transformation requiring 6 parameters, consisting only of translation and rotation.
   _Why:_ The question specifies that the transformation must preserve the property that 'parallel lines remain parallel' but does not necessarily preserve angles. According to the provided slides, an affine transformation is characterized by the fact that 'parallel lines remain parallel' but it is 'not angle-preserving', and it requires 12 parameters (3 translation + 3 rotation + 3 scale + 3 shear) (2- Homogeneous Coordinates, p.30). A similarity transformation preserves angles (p.30), a projective transformation allows parallel lines to no longer stay parallel (p.31), and a rigid body transformation is a subset of affine transformations that only uses translation and rotation (p.29).  _Evidence:_ 2- Homogeneous Coordinates, p.29-32

**13. [Points and Lines at Infinity / understand]** In the context of projective geometry and homogeneous coordinates, which of the following best describes the relationship between parallel lines and points at infinity?
   A. Parallel lines are treated as having no intersection point in the projective model.
   B. All lines that are parallel to one another meet at a single common point at infinity. (correct)
   C. Every pair of parallel lines intersects at a unique vanishing point located on the horizon line.
   D. The direction of a line at infinity is determined solely by its distance from the origin.
   _Why:_ In projective geometry using homogeneous coordinates, all parallel lines meet at one specific point at infinity (2- Homogeneous Coordinates, p.57). This concept is illustrated by how parallel railroad tracks appear to converge at a single vanishing point on the horizon (2- Homogeneous Coordinates, p.59). The other options are incorrect because: parallel lines do indeed have an intersection point in this model (2- Homogeneous Coordinates, p.57); while every direction has a vanishing point, all lines sharing that specific direction (parallel lines) meet at the same single point, not each pair having a unique one (2- Homogeneous Coordinates, p.9); and the direction of the line is what defines the point/line at infinity, rather than its distance from the origin (2- Homogeneous Coordinates, p.56).  _Evidence:_ 2- Homogeneous Coordinates, p.53-57; 2- Homogeneous Coordinates, p.58-60; 2- Homogeneous Coordinates, p.64-65; 2- Homogeneous Coordinates, p.9-13

**14. [Camera Extrinsics & Intrinsics / remember]** Which set of intrinsic parameters is included in the definition of a unit camera?
   A. $c$ only
   B. $c$, $x_H$, and $y_H$ (correct)
   C. $c$, $x_H$, $y_H$, $m$, and $s$
   D. $c, x_H, y_H, m, s, \text{and } q_1, q_2, 	extdots$
   _Why:_ According to the classification of cameras, a unit camera includes the intrinsic parameters $c$ and the coordinates $x_H, y_H$ (3- Camera Parameters Extrinsics and Intrinsic, p.68). The option containing only $c$ refers to a normalized camera (3- Camera Parameters Extrinsics and Intrinsic, p.68). The option including $m$ and $s$ refers to an ideal or Euclidian camera (3- Camera Parameters Extrinsics and Intrinsic, p.68). The option including distortion coefficients $q_1, q_2, 	extdots$ refers to a general camera (3- Camera Parameters Extrinsics and Intrinsic, p.68).  _Evidence:_ 3- Camera Parameters Extrinsics and Intrinsic, p.14-18

**15. [Camera Extrinsics & Intrinsics / apply]** A researcher is modeling a camera system that includes rotation ($R$), translation ($X_0$), a scaling factor ($c$), and the coordinates of the principal point $(x_H, y_H)$, but does not account for skew or scaling factors like $m$ and $s$. Based on the classification of cameras, which model is being used?
   A. normalized camera
   B. unit camera (correct)
   C. ideal camera
   D. Euclidian camera
   _Why:_ The researcher's model includes extrinsic parameters ($X_0$ and $R$) as well as the intrinsic parameters $c$ (scaling factor) and $(x_H, y_H)$ (principal point coordinates). According to the classification table, a camera that includes $X_0$, $R$, $c$, and $x_H, y_H$ is defined as a unit camera (3- Camera Parameters Extrinsics and Intrinsic, p.68). The normalized camera only includes $X_0$, $R$, and $c$ (3- Camera Parameters Extrinsics and Intrinsic, p.68). The ideal and Euclidian cameras are more complex as they also include parameters $m$ and $s$ (3- Camera Parameters Extrinsics and Intrinsic, p.68).  _Evidence:_ 3- Camera Parameters Extrinsics and Intrinsic, p.14-18

**16. [Camera Calibration & Mapping / understand]** Which of the following statements best describes the relationship between a camera's intrinsic parameters and its classification?
   A. A camera is considered uncalibrated if its intrinsic parameters are known but do not change over time.
   B. The process of obtaining the intrinsic parameters of a camera is referred to as camera calibration. (correct)
   C. A camera is classified as metric if its intrinsic parameters are unknown and must be estimated.
   D. An ideal camera model is characterized by having more parameters than a general camera model.
   _Why:_ According to the provided text, the process of obtaining the intrinsics is called camera calibration (3- Camera Parameters Extrinsics and Intrinsic, p.70). Regarding the other options: a camera is called uncalibrated if the intrinsics are unknown, not known (3- Camera Parameters Extrinsics and Intrinsic, p.70); a camera is called metric if the intrinsics are known and do not change (3- Camera Parameters Extrinsics and Intrinsic, p.70); and the general camera model has $11+N$ parameters, which is more than the 7 parameters of an ideal camera (3- Camera Parameters Extrinsics and Intrinsic, p.69).  _Evidence:_ 3- Camera Parameters Extrinsics and Intrinsic, p.69-70; 3- Camera Parameters Extrinsics and Intrinsic, p.38-44

**17. [Camera Calibration & Mapping / apply]** A vision engineer is modeling an affine camera system. If they decide to expand their model from a standard affine calibration matrix to include additional unknown offsets ($\Delta x$ and $\Delta y$) in the principal point coordinates, how will the total number of parameters change?
   A. The number of parameters remains 11.
   B. The number of parameters increases by 2. (correct)
   C. The number of parameters increases by 5.
   D. The number of parameters decreases to 9.
   _Why:_ An affine camera calibration matrix ($\text{K}$) already contains 11 parameters (6 extrinsic + 5 intrinsic) (3- Camera Parameters Extrinsics and Intrinsic, p.69). The 'general' camera model is defined as having $11+N$ parameters because it includes additional offsets $\Delta x$ and $\Delta y$ added to the principal point coordinates $x_H$ and $y_H$ (3- Camera Parameters Extrinsics and Intrinsic, p.69). Therefore, adding these two specific unknown offsets increases the parameter count by 2.  _Evidence:_ 3- Camera Parameters Extrinsics and Intrinsic, p.69-70

**18. [Robotic Kinematics & DH Parameters / apply]** A robotic manipulator is being modeled using Denavit-Hartenberg (DH) parameters. The fourth joint ($q_4$) is a prismatic joint that translates along the $x_2$ axis, and its associated DH parameter table contains the following values for link 4: $a_4 = 0$, $\alpha_4 = 0$, $d_4 = q_4$, and $\theta_4 = 0$. Based on this configuration, which of the following correctly identifies the nature of the joint variable and its effect on the DH parameters?
   A. The joint variable is the link offset $d_4$ because it is a prismatic joint. (correct)
   B. The joint variable is the joint angle $\theta_4$ because it defines the rotation around the $z$-axis.
   C. The joint variable is the link length $a_4$ because it represents the distance between axes.
   D. The joint variable is the link twist $\alpha_4$ because it represents the angle between $z$-axes.
   _Why:_ In Denavit-Hartenberg parameterization, for a prismatic joint, the variable parameter is the link offset ($d_i$) (Lecture-Slides (1), p.143). In the provided example for Link 4, $d_4$ is assigned the value $q_4$, which represents the translation of the prismatic joint (Lecture-Slides (1), p.170). The other parameters ($a_4, \alpha_4, \theta_4$) are constants in this specific link's configuration.  _Evidence:_ Lecture-Slides (1), p.142-143; Lecture-Slides (1), p.170-171

**19. [Robotic Kinematics & DH Parameters / analyze]** A roboticist is configuring a four-joint manipulator where the first three joints are revolute ($q_1, q_2, q_3$) and the fourth joint ($q_4$) is prismatic. If the DH parameter table for this manipulator specifies that $d_4 = q_4$ and $\theta_4 = 0$, which of the following best describes the mechanical behavior of the fourth joint?
   A. The fourth joint provides rotational motion around the $z_3$ axis.
   B. The fourth joint provides linear translation along the $z_3$ axis. (correct)
   C. The fourth joint provides linear translation along the $x_3$ axis.
   D. The fourth joint provides rotational motion with a variable offset along the $z_3$ axis.
   _Why:_ According to the DH parameter definitions, for a prismatic joint, the parameter $d_i$ is the variable ($\text{Prismatic: variable } d_i$) (Lecture-Slides (1), p.143). In the provided example where $d_4 = q_4$, the joint variable $q_4$ represents a translation along the $z$-axis (specifically the axis of the preceding frame, which in this context is $z_3$). The other options are incorrect because $\theta_i$ is the variable for revolute joints (Lecture-Slides (1), p.143), and the table shows $\theta_4$ is a constant ($0$), not a variable.  _Evidence:_ Lecture-Slides (1), p.142-143

**20. [Homogeneous Transformations in Robotics / apply]** A roboticist is modeling a three-link serial manipulator with coordinate frames {0}, {1}, {2}, and {3}. If the transformation from frame 0 to frame 1 is given by $^0T_1$, from frame 1 to frame 2 is $^1T_2$, and from frame 2 to frame 3 is $^2T_3$, how should the total transformation from the base (frame 0) to the end-effector (frame 3) be calculated?
   A. $^3T_0 = {}^3T_2 \times {}^2T_1 \times {}^1T_0$
   B. $^0T_3 = {}^0T_1 + {}^1T_2 + {}^2T_3$
   C. $^0T_3 = {}^0T_1 \times {}^1T_2 \times {}^2T_3$ (correct)
   D. $^0T_3 = {}^3T_2 \times {}^2T_1 \times {}^1T_0$
   _Why:_ To find the transformation from the base (frame 0) to the end-effector (frame 3), one must perform the composition of the individual transformations between successive links. The correct mathematical relationship for this composition is $^0T_3 = {}^0T_1 \times {}^1T_2 \times {}^2T_3$ (Lecture-Slides (1), p.137; Lecture-Slides (1), p.138; Lecture-Slides (1), p.109). The other options are incorrect because transformation composition involves matrix multiplication in a specific order of successive frames, not addition or reversing the chain from end-effector to base.  _Evidence:_ Lecture-Slides (1), p.136-138; Lecture-Slides (1), p.107-109

**21. [Homogeneous Transformations in Robotics / analyze]** A roboticist is analyzing a sequence of coordinate transformations for a manipulator. If the transformation from frame A to frame B is represented by $^A_BT$ and the transformation from frame B to frame C is represented by $^B_CT$, which expression correctly represents the transformation of frame C expressed in frame A?
   A. $^A_CT = ^B_CT \text{ } ^A_BT$
   B. $^A_CT = ^A_BT \text{ } ^B_CT$ (correct)
   C. $^A_CT = ^A_BB^{-1}T \text{ } ^B_CT$
   D. $^A_CT = ^B_CT \text{ } ^C_AT$
   _Why:_ The composition of transformations between successive frames follows the rule where the transformation from frame A to frame C is found by multiplying the transformation from A to B with the transformation from B to C ($^A_CT = ^A_BT \text<0xA0>^B_CT$), as shown in the transform equation diagrams (Lecture-Slides (1), p.109).  _Evidence:_ Lecture-Slides (1), p.136-138

**22. [Jacobian Matrices & Differential Motion / apply]** A roboticist is analyzing a two-link planar manipulator where the end-effector position $(x, y)$ is determined by link lengths $l_1$ and $l_2$ and joint angles $\theta_1$ and $\theta_2$. If they need to calculate the instantaneous velocity of the end-effector $(\dot{x}, \dot{y})$ based on the known joint velocities $(\dot{\theta}_1, \dot{\theta}_2)$, which matrix operation should be performed?
   A. Multiply the Jacobian matrix $J$ by the vector of angular velocities $\dot{\theta}$ (correct)
   B. Multiply the transpose of the Jacobian matrix $J^T$ by the joint velocity vector $\dot{\theta}$
   C. Multiply the Jacobian matrix $J$ by the differential change in joint angles $\delta\theta$
   D. Integrate the Jacobian matrix $J$ with respect to time
   _Why:_ The relationship between the time derivative of the end-effector position ($\dot{x}$) and the time derivative of the generalized coordinates ($\dot{q}$) is defined by the equation $\dot{x} = J(q) \dot{q}$ (Lecture-Slides (1), p.190). In this specific case, for a two-link manipulator, the velocity vector $[\dot{x}; \dot{y}]$ is obtained by multiplying the Jacobian matrix $J$ by the joint velocity vector $[\dot{\theta}_1; \dot{\theta}_2]$ (Lecture-Slides (1), p.191). The other options are incorrect because: multiplying by the transpose is not the standard definition for velocity propagation, $\delta\theta$ refers to differential changes in position rather than velocities, and integration is not used to relate these instantaneous rates.  _Evidence:_ Lecture-Slides (1), p.190-191; Lecture-Slides (1), p.234

**23. [Jacobian Matrices & Differential Motion / analyze]** A roboticist is analyzing a complex representation $x$ that combines position and rotation components ($x = [x_P^T, x_R^T]^T$). They have determined the relationship between the velocities of the generalized coordinates $\dot{q}$ and the velocities of this representation $\dot{x}$ using an error/transformation matrix $E(x)$ and a base Jacobian $J_0(q)$. If the robot's configuration changes such that the structure of $J_0(q)$ remains the same but the transformation matrix $E(x)$ is modified, how will this affect the resulting Jacobian $J_x(q)$?
   A. The Jacobian $J_x(q)$ will remain unchanged because it only depends on the base Jacobian $J_0(q)$.
   B. The Jacobian $J_x(q)$ will change because it is calculated as the product of $E(x)$ and $J_0(q)$. (correct)
   C. The Jacobian $J_x(q)$ will scale linearly with the individual elements of $J_0(q)$, regardless of $E(x)$.
   D. The Jacobian $J_x(q)$ will be transformed into a scalar value since $E(x)$ is a transformation matrix.
   _Why:_ The Jacobian for the representation $x$ is defined by the decomposition $J_x(q) = E(x) J_0(q)$ (Lecture-Slides (1), p.202). Because the total Jacobian is a product of the error/transformation matrix $E(x)$ and the base Jacobian $J_0(q)$, any change to the transformation matrix $E(x)$ will directly result in a change to the final Jacobian $J_x(q)$. The other options are incorrect because: the Jacobian is not independent of $E(x)$ (p.202); it does not scale based solely on $J_0(q)$ elements without considering $E(x)$ (p.202); and the product of a transformation matrix and a Jacobian matrix results in a matrix, not a scalar (p.202).  _Evidence:_ Lecture-Slides (1), p.201-202

**24. [Robot Control & Navigation / understand]** What is a primary limitation of using open-loop control for a robot's trajectory?
   A. It cannot adapt or correct the trajectory if environmental dynamics change. (correct)
   B. It requires the robot to use complex feedback matrices to drive error to zero.
   C. It is unable to handle non-holonomic constraints or MIMO systems.
   D. It depends on knowing the map at every time step to function.
   _Why:_ Open-loop control has the disadvantage that it does not adapt or correct the trajectory if dynamical changes of the environment occur (Lecture-Slides (1), p.463). Feedback control is specifically used to drive error to zero (Lecture-Slides (1), p.464), and map-based navigation requires the robot to know its position at every time step (Lecture-Slides (1), p.664).  _Evidence:_ Lecture-Slides (1), p.463-465; Lecture-Slides (1), p.661-665; Lecture-Slides (1), p.466-470

**25. [Robot Control & Navigation / apply]** A mobile robot is tasked with navigating through a dynamic warehouse where obstacles are frequently moved. If the engineer chooses to implement an open-loop control strategy to execute a pre-computed trajectory consisting of straight lines and circular segments, what is the most likely consequence when an obstacle is placed directly in the robot's path during execution?
   A. The robot will successfully deviate from its path to avoid the obstacle because the controller uses feedback to correct errors.
   B. The robot will continue along its pre-computed trajectory without adapting to the new obstacle. (correct)
   C. The robot will automatically re-compute a smoother trajectory with updated acceleration profiles.
   D. The robot will switch to behavior-based navigation to detect and bypass the obstacle.
   _Why:_ Open-loop control involves pre-computing a smooth trajectory (e.g., using straight lines and circles) before execution, but a major disadvantage is that it does not adapt or correct the trajectory if dynamical changes occur in the environment (Lecture-Slides (1), p.463). Therefore, the robot would not recognize or react to the new obstacle. The other options are incorrect because: feedback control is required for error correction and adaptation (Lecture-Slides (1), p.464); re-computing a smoother trajectory is not an inherent feature of open-loop control; and switching to behavior-based navigation is a different paradigm of navigation, not a feature of the open-loop controller itself (Lecture-Slides (1), p.662, p.663).  _Evidence:_ Lecture-Slides (1), p.463-465

**26. [Sensors (Laser/Lidar) / remember]** In terms of the physical medium used for measurement, how does the propagation speed of electromagnetic signals compare to that of sound waves in range sensors?
   A. Electromagnetic signals travel one million times faster than sound waves. (correct)
   B. Electromagnetic signals travel at the same speed as sound waves but with higher frequency.
   C. Sound waves travel one million times faster than electromagnetic signals.
   D. The speed of electromagnetic signals is significantly slower than the speed of sound.
   _Why:_ According to the lecture slides, electromagnetic signals (used in laser/LIDAR) travel one million times faster than sound waves (used in ultrasonic sensors). Specifically, the propagation speed of sound is 0.3 m/ms, while the propagation speed of electromagnetic signals is 0.3 m/ns (Lecture-Slides (1), p.534).  _Evidence:_ Lecture-Slides (1), p.531-534

**27. [Map Representation & Topology / understand]** In a topological decomposition of a map, what do the nodes and edges specifically represent?
   A. Nodes represent distances and edges represent connectivity
   B. Nodes represent locations and edges represent connectivity (correct)
   C. Nodes represent geometric shapes and edges represent spatial scales
   D. Nodes represent distinct landmarks and edges represent probability distributions
   _Why:_ In topological decomposition, nodes are used to represent locations while edges represent the connectivity between those locations (Lecture-Slides (1), p.694). The other options are incorrect because: distances and edges representing connectivity is a misidentification of what nodes do; nodes as geometric shapes or landmarks refers to different types of features or higher-level representations rather than the fundamental definition of topological decomposition; and while high-level features can be nodes, the structural definition of the decomposition itself is location and connectivity.  _Evidence:_ Lecture-Slides (1), p.694-697

**28. [Map Representation & Topology / analyze]** A robot is navigating an environment where it must transition from identifying high-level landmarks like the Eiffel Tower to traversing specific narrow corridors. If the system utilizes a hybrid representation that combines topological decomposition with metric information, how would the relationship between a 'Building' node and a 'Door' node be most accurately characterized?
   A. The connection is defined solely by the connectivity of nodes without any distance values.
   B. The connection is represented as an edge containing a specific distance value of approximately 50 m. (correct)
   C. The connection is part of a continuous line-map using $(x, y, \theta)$ pose notation.
   D. The connection is treated as a high-level feature with low volume and no ambiguity.
   _Why:_ In a hybrid representation (Topological Decomposition + metric), edges connect nodes and represent distances (Lecture-Slides (1), p.697). In the provided example of this hybrid map, the edge between 'Building' and 'Door' is explicitly labeled with a distance of $\sim 50\text{ m}$ (Lecture-Slides (1), p.697). The other options are incorrect because: a topological map alone uses connectivity/nodes/edges without metric distance (Lecture-Slides (1), p.694); a continuous line-map is a different type of representation using coordinates (Lecture-Slides (1), p.685, p.689); and while high-level features have low volume and few ambiguities, the hybrid edge specifically adds the metric distance component (Lecture-Slides (1), p.689).  _Evidence:_ Lecture-Slides (1), p.694-697; Lecture-Slides (1), p.688-693; Lecture-Slides (1), p.684-685

**29. [Feature Extraction & Recognition / understand]** When using an Inverted File system for efficient object or scene recognition in large databases, how is each node within the vocabulary tree associated with the images?
   A. Each node is linked to a list of images that contain an instance of that specific node (correct)
   B. Each node represents a unique image from the database
   C. Each node is mapped directly to a high-dimensional descriptor space
   D. Each node contains only the pixels of a single reference image
   _Why:_ In the context of efficient recognition, a Vocabulary Tree is built via hierarchical clustering, and the Inverted File system is used such that each node in the tree is associated with a list of images containing an instance of that node (Lecture-Slides (1), p.589).  _Evidence:_ Lecture-Slides (1), p.587-590

**30. [Feature Extraction & Recognition / apply]** A developer is implementing a system to find specific objects within a database containing millions of images. To ensure the search remains efficient as the database grows, which implementation strategy should be used for the Vocabulary Tree?
   A. Perform a direct pixel-by-pixel comparison between the test image and every image in the database.
   B. Use an Inverted File system where each node in the tree is linked to a list of images containing an instance of that node. (correct)
   C. Map all image regions directly into a single global descriptor space without hierarchical aggregation.
   D. Apply a continuous transformation matrix to all features to ensure they match the root node.
   _Why:_ To achieve efficient recognition in large databases (e.g., millions of images), a Vocabulary Tree can be built via hierarchical clustering and paired with an Inverted File system. In this system, each node in the tree is associated with a list of images that contain an instance of that specific node (Lecture-Slides (1), p.589). Direct pixel comparison is not mentioned as an efficient method for large databases, and the Inverted File system specifically relies on the association between nodes and image lists.  _Evidence:_ Lecture-Slides (1), p.587-590
