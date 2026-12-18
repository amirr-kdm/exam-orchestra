# exam_multi_iwf

**1. [Camera Sensor & Light Properties / remember]** Which of the following best describes the relationship between light intensity and photons at the camera sensor?
   A. Intensity is proportional to the number of photons reaching the pixel (correct)
   B. Intensity is determined solely by the aperture size regardless of photon count
   C. Intensity is inversely proportional to the number of photons reaching the pixel
   D. Intensity represents the energy of a single photon multiplied by the Planck constant
   _Why:_ Intensity is directly proportional to the number of photons that reach the sensor (pixel) (1- Camera Basics and Light Propagation , p.71). The other options are incorrect because: the aperture size affects intensity but does not define the relationship with photon count (1- Camera Basics and Light Propagation , p.72), intensity is not inversely proportional to photon count (1- Camera Basics and Light Propagation , p.71), and while energy involves the Planck constant, intensity depends on the quantity of photons reaching the sensor (1- Camera Basics and Light Propagation , p.70, p.71).  _Evidence:_ 1- Camera Basics and Light Propagation , p.70-74

**2. [Image Formation & Artifacts / understand]** When performing demosaicing to obtain RGB values for all pixels in an image, where are errors most likely to occur?
   A. In regions of uniform color
   B. Around edges (correct)
   C. Within the camera aperture
   D. In the center of the image
   _Why:_ Demosaicing is the process of interpolating missing color values to obtain RGB values for all pixels. This interpolation process inherently leads to errors, which typically occur around edges (1- Camera Basics and Light Propagation, p.16).  _Evidence:_ 1- Camera Basics and Light Propagation , p.15-17

**3. [Pinhole Camera Model & Optics / remember]** Which of the following is one of the three fundamental assumptions made in the pinhole camera and thin lens model?
   A. The speed of light remains constant across different materials
   B. Image points lie on a plane (correct)
   C. Light travels along the path that maximizes travel time
   D. Sensor elements convert photons into electric charge
   _Why:_ According to the pinhole camera model assumptions, it is assumed that image points lie on a plane (1- Camera Basics and Light Propagation , p.41). The other options are incorrect because: light travels at different speeds in different materials (1- Camera Basics and Light Propagation , p.30); light travels along the fastest path, not the maximum time path (1- Camera Basics and Light Propagation , p.30); and while sensor elements do convert photons to charge, this is a description of how sensors work rather than one of the specific geometric assumptions of the pinhole/thin lens model (1- Camera Basics and Light Propagation , p.71).  _Evidence:_ 1- Camera Basics and Light Propagation , p.39-42; 1- Camera Basics and Light Propagation , p.30-34

**4. [Pinhole Camera Model & Optics / analyze]** When using a lens to approximate a pinhole camera model, what is the primary consequence of allowing light rays to pass further away from the center of the lens?
   A. A reduction in the total number of photons reaching the sensor
   B. An increase in the error of the approximation (correct)
   C. The creation of a larger field of view
   D. A decrease in the exposure time required
   _Why:_ According to the principles of lens approximation, while a lens acts as an approximation of a pinhole, the further away a beam passes from the center of the lens, the larger the error becomes (1- Camera Basics and Light Propagation , p.39). Allowing more rays through (larger aperture) might increase light but specifically increases this approximation error.  _Evidence:_ 1- Camera Basics and Light Propagation , p.39-42

**5. [Light Propagation Models / remember]** Which of the following is one of the three models used in physics to describe light propagation?
   A. Particle/quantum optics based on the wave–particle duality (correct)
   B. Refraction-based modeling using Snell's law
   C. Thermal radiation modeling via blackbody temperature
   D. Electromagnetic field modeling via ray tracing
   _Why:_ According to the physics models for light propagation, there are three specific models: Geometric or ray optics, Wave optics based on Maxwell’s equations, and Particle/quantum optics based on the wave–particle duality (1- Camera Basics and Light Propagation , p.27). The other options describe concepts related to light (like Snell's law or ray tracing) but are not listed as one of the three fundamental models for describing propagation in the provided text.  _Evidence:_ 1- Camera Basics and Light Propagation , p.27-29

**6. [Homogeneous Coordinates Conversion / apply]** A point in 3D space is represented by the homogeneous coordinate vector $\mathbf{X} = [4, 8, 12, 2]^T$. What are its corresponding Euclidean coordinates?
   A. [4, 8, 12]
   B. [2, 4, 6] (correct)
   C. [8, 16, 24]
   D. [0.5, 1, 1.5]
   _Why:_ To convert from a 4-element homogeneous vector $[U, V, W, T]^T$ to its 3D Euclidean representation, one must divide the first three components by the fourth component ($T$), resulting in $[U/T, V/T, W/T]^T$ (2- Homogeneous Coordinates, p.20). In this case, dividing each component of $[4, 8, 12, 2]^T$ by $2$ yields $[4/2, 8/2, 12/2]^T = [2, 4, 6]^T$. The option [4, 8, 12] is incorrect as it fails to perform the division. The option [8, 16, 24] is incorrect because it multiplies by $T$ instead of dividing. The option [0.5, 1, 1.5] is incorrect as it represents the result of dividing $T$ by the other components.  _Evidence:_ 2- Homogeneous Coordinates, p.19-20

**7. [Projective Geometry & Vanishing Points / understand]** In the context of perspective projection, which of the following best describes how parallel lines are represented in an image?
   A. Parallel lines maintain equidistant spacing in a pinhole camera projection.
   B. Mapped parallel lines intersect at a specific vanishing point. (correct)
   C. Parallel lines are transformed into perpendicular lines during central projection.
   D. The direction of parallel lines is lost because they no longer share a common intersection.
   _Why:_ In perspective projection, while straight lines remain straight, parallel lines may not remain parallel in the image; instead, mapped parallel lines intersect at a vanishing point, which serves as the 'point at infinity' for those lines (2- Homogeneous Coordinates, p.7, p.8, p.9). The other options are incorrect because: pinhole cameras are not length-preserving and do not preserve the equidistant property of parallel lines (2- Homogeneous Coordinates, p.6); they do not necessarily become perpendicular (2- Homogeneous Coordinates, p.6); and every direction has exactly one vanishing point where the lines meet (2- Homogeneous Coordinates, p.9).  _Evidence:_ 2- Homogeneous Coordinates, p.6-8; 2- Homogeneous Coordinates, p.9-13

**8. [Projective Geometry & Vanishing Points / analyze]** In a pinhole camera model performing perspective projection, which of the following best describes the relationship between parallel lines in the scene and their representation on the image plane?
   A. The angles between the parallel lines are preserved, so they remain parallel in the projection.
   B. The lines are mapped to straight lines that intersect at a single vanishing point. (correct)
   C. The transformation is length-preserving, meaning the distance between the lines remains constant.
   D. The lines maintain their original Euclidean distance from each other regardless of depth.
   _Why:_ In a pinhole camera model, while straight lines are mapped to straight lines (line-preserving), parallel lines in the scene may not remain parallel in the projection; instead, all mapped parallel lines intersect at a vanishing point, which represents the 'point at infinity' for those lines (2- Homogeneous Coordinates, p.6; 2- Homogeneous Coordinates, p.7; 2- Homogeneous Coordinates, p.9). The transformation is not angle-preserving, so angles between lines can change (2- Homogeneous Coordinates, p.6), and it is not length-preserving as the size of objects is inversely proportional to distance (2- Homogeneous Coordinates, p.6).  _Evidence:_ 2- Homogeneous Coordinates, p.6-8; 2- Homogeneous Coordinates, p.9-13

**9. [2D/3D Transformations & Matrices / apply]** Which of the following correctly identifies the number of parameters required for an affine transformation, which preserves parallel lines but does not necessarily preserve angles?
   A. 6 parameters
   B. 7 parameters
   C. 12 parameters (correct)
   D. 15 parameters
   _Why:_ An affine transformation is characterized by the property that parallel lines remain parallel, though angles are not necessarily preserved (2- Homogeneous Coordinates, p.30). This specific type of transformation requires 12 parameters, consisting of 3 translation, 3 rotation, 3 scale, and 3 shear components (2- Homogeneous Coordinates, p.30). The other options are incorrect because: 6 parameters define a rigid body transformation (2- Homogeneous Coordinates, p.29); 7 parameters define a similarity transformation (2- Homogeneous Coordinates, p.30); and 15 parameters define a projective transformation (2- Homogeneous Coordinates, p.31).  _Evidence:_ 2- Homogeneous Coordinates, p.29-32; 2- Homogeneous Coordinates, p.33-35

**10. [Line Equations & Intersections / apply]** Given a point $\mathbf{x} = [x, y, 1]^T$ and a line $\mathbf{l} = [l_1, l_2, l_3]^T$, which condition defines the incidence of the point on the line?
   A. The dot product of the point and the line vector is zero ($\mathbf{x} \cdot \mathbf{l} = 0$) (correct)
   B. The determinant of the matrix formed by $\mathbf{x}$ and $\mathbf{l}$ is zero
   C. The cross product of the point and the line vector is zero
   D. The sum of the products of their corresponding components is one
   _Why:_ A point lies on a line in homogeneous coordinates if and only if their dot product equals zero ($\mathbf{x} \cdot \mathbf{l} = 0$) (2- Homogeneous Coordinates, p.42). The other options describe different mathematical relationships that do not define the incidence of a point on a line.  _Evidence:_ 2- Homogeneous Coordinates, p.40-43

**11. [Line Equations & Intersections / analyze]** When finding the intersection point $\mathbf{x} = [x, y, 1]^T$ of two lines $l_1$ and $l_2$ using Cramer's rule, which of the following correctly describes the relationship between the Euclidean coordinates $(x, y)$ and the determinants derived from the system?
   A. The Cartesian coordinate $x$ is calculated by the ratio of the determinant $D_1$ to the determinant $D_3$. (correct)
   B. The Cartesian coordinate $y$ is calculated by the ratio of the determinant $D_2$ to the determinant $D_1$.
   C. The Cartesian coordinate $x$ is calculated by the ratio of the determinant $D_3$ to the determinant $D_1$.
   D. The Cartesian coordinate $y$ is calculated by the ratio of the determinant $D_3$ to the determinant $D_2$.
   _Why:_ According to the derivation using Cramer's rule for intersecting lines, the coordinates are found as $x = D_1/D_3$ and $y = D_2/D_3$. Therefore, $x$ is the ratio of $D_1$ to $D_3$ (2- Homogeneous Coordinates, p.46). The other options incorrectly pair the determinants for the calculation of $x$ or $y$ (2- Homogeneous Coordinates, p.46, p.47).  _Evidence:_ 2- Homogeneous Coordinates, p.44-46; 2- Homogeneous Coordinates, p.47-48

**12. [Points and Lines at Infinity / understand]** In the context of projective geometry and homogeneous coordinates, which of the following best describes the relationship between parallel lines and points at infinity?
   A. Parallel lines are no longer considered parallel because they intersect at a vanishing point. (correct)
   B. Parallel lines have distinct direction vectors in the homogeneous coordinate system that prevent them from meeting.
   C. A set of parallel lines is characterized by having multiple different points of intersection at infinity.
   D. Parallel lines appear to converge due to the limitations of bearing-only sensors.
   _Why:_ In projective geometry, all parallel lines meet at a single point at infinity, which is also known as a vanishing point (2- Homogeneous Coordinates, p.57; 2- Homogeneous Coordinates, p.58; 2- Homogeneous Coordinates, p.59). The concept of the vanishing point implies that 'parallel lines are not parallel anymore' because they intersect at this specific point (2- Homogeneous and Euclidean Coordinates, p.9).  _Evidence:_ 2- Homogeneous Coordinates, p.9-13; 2- Homogeneous Coordinates, p.58-60; 2- Homogeneous Coordinates, p.53-57

**13. [Camera Extrinsics & Intrinsics / remember]** In a pinhole camera model where the principal point is the origin of the image coordinate system and the x- and y-axes of the image coordinate system are aligned with the x- and y-axes of the world coordinate system, what is the distance between the origin and the image plane?
   A. 1 (correct)
   B. 0
   C. The scaling factor c
   D. The rotation matrix components
   _Why:_ According to the example provided for a specific pinhole camera configuration where the principal point is at the origin and the axes are aligned with the world coordinate system, the distance between the origin and the image plane is 1 (3- Camera Parameters Extrinsics and Intrinsic, p.63).  _Evidence:_ 3- Camera Parameters Extrinsics and Intrinsic, p.63-66

**14. [Camera Extrinsics & Intrinsics / apply]** A researcher is analyzing a camera model that includes extrinsic parameters $X_0$ and $R$, and intrinsic parameters consisting of a scaling factor $c$ and the coordinates $(x_H, y_H)$, but excludes the parameters $m$ and $s$. Which specific camera type from the classification is being used?
   A. affine camera
   B. unit camera (correct)
   C. ideal camera
   D. Euclidian camera
   _Why:_ The camera model includes extrinsic parameters $X_0$ and $R$, and intrinsic parameters $c$ and $(x_H, y_H)$, but excludes $m$ and $s$. According to the classification of cameras, a unit camera is specifically defined by including $X_0$, $R$, $c$, and $(x_H, y_H)$ (3- Camera Parameters Extrinsics and Intrinsic, p.68). An ideal camera includes these parameters plus $m$ and $s$ (3- Camera Parameters Extrinsics and Intrinsic, p.68). A Euclidian camera also includes $m$ and $s$ (3- Camera Parameters Extrinsics and Intrinsic, p.68). An affine camera excludes both $c$ and $(x_H, y_H)$, instead including $m$ and $s$ (3- Camera Parameters Extrinsics and Intrinsic, p.68).  _Evidence:_ 3- Camera Parameters Extrinsics and Intrinsic, p.67-68

**15. [Camera Calibration & Projection Mapping / analyze]** When decomposing the camera mapping process into its constituent stages, which of the following best describes the relationship between the ideal perspective projection and the final sensor-based image?
   A. The ideal perspective projection represents the first step, which is then followed by mapping to the sensor coordinate system and finally compensating for non-ideal distortions. (correct)
   B. The ideal perspective projection serves as a compensation step to correct for errors introduced during the rigid body transformation of the camera extrinsically.
   C. The process begins with mapping to the sensor coordinates and concludes with an idealized central projection to ensure all rays are straight lines.
   D. The final stage of the mapping process is the application of the ideal perspective projection to account for lens distortion and pixel placement.
   _Why:_ The camera mapping is defined as a three-step process: first, the ideal perspective projection to the image plane; second, mapping to the sensor coordinate system (the location of the pixels); and third, compensation for the fact that the previous two mappings are idealized (3- Camera Parameters Extrinsics and Intrinsic, p.19). Therefore, the ideal projection is the initial step, followed by sensor mapping and error compensation.  _Evidence:_ 3- Camera Parameters Extrinsics and Intrinsic, p.19-25

**16. [Camera Calibration & Projection Mapping / analyze]** In a camera calibration process, if you are analyzing the mapping from the image plane to the sensor coordinate system, which of the following represents a linear error that must be accounted for?
   A. The distortion of rays caused by a non-ideal lens
   B. A scale difference between the x and y axes due to chip design (correct)
   C. The rotation of the camera relative to the world coordinate system
   D. The displacement of the camera center from the origin
   _Why:_ The mapping from the image plane to the sensor involves compensating for linear errors. These include scale differences in x and y based on chip design, shear compensation, and the location/shift of the principal point (3- Camera Parameters Extrinsics and Intrinsic, p.36, p.37, p.38). Lens distortion is considered a non-linear error (3- Camera Parameters Extrinsics and Intrinsic, p.44), camera rotation is part of the extrinsic parameters/rigid body transformation (3- Camera Parameters Extrinsics and Intrinsic, p.20), and the camera center displacement is related to the extrinsic parameters ($X_O, Y_O, Z_O$) (3- Camera Parameters Extrinsics and Intrinsic, p.31).  _Evidence:_ 3- Camera Parameters Extrinsics and Intrinsic, p.29-31; 3- Camera Parameters Extrinsics and Intrinsic, p.32-37; 3- Camera Parameters Extrinsics and Intrinsic, p.38-44; 3- Camera Parameters Extrinsics and Intrinsic, p.19-25

**17. [Robotic Kinematics & DH Parameters / understand]** In the Denavit-Hartenberg parameterization of a robotic manipulator, which parameter is considered variable for a prismatic joint?
   A. joint angle ($\theta_i$)
   B. link twist ($\alpha_i$)
   C. link offset ($d_i$) (correct)
   D. link length ($a_i$)
   _Why:_ For a prismatic joint, the link offset ($d_i$) is the variable parameter. In contrast, for a revolute joint, the joint angle ($\theta_i$) is the variable parameter.  _Evidence:_ Lecture-Slides (1), p.142-143

**18. [Robotic Kinematics & DH Parameters / apply]** A robotic manipulator consists of a sequence of joints where the fourth joint is prismatic and the third joint is revolute. If the motion for this prismatic joint occurs along the $x_2$ axis, which parameter in the DH table will be the variable representing this joint's motion?
   A. the link offset $d_4$ (correct)
   B. the joint angle $\theta_4$
   C. the link length $a_4$
   D. the link twist $\alpha_4$
   _Why:_ According to the provided lecture slides, for a prismatic joint, the variable parameter is the link offset $d_i$ (Lecture-Slides (1), p.143). In Example 3, it is explicitly shown that for a prismatic joint $q_4$ with translation along the $x_2$ axis, the parameter $d_4$ is equal to the variable $q_4$ (Lecture-Slides (1), p.169). The other parameters ($a_i$, $\alpha_i$, and $\theta_i$) are not the variable components for a prismatic joint's translation.  _Evidence:_ Lecture-Slides (1), p.142-143; Lecture-Slides (1), p.168-169

**19. [Homogeneous Transformations in Robotics / apply]** Given a robotic arm where frame 0 is the base and there are three successive links, which matrix multiplication correctly represents the forward kinematics to find the transformation from the base frame (0) to the end-effector frame (3)?
   A. $^0T_1 \times ^1T_2 \times ^2T_3$ (correct)
   B. $^3T_2 \times ^2T_1 \times ^1T_0$
   C. $^0T_3 \times ^3T_2 \times ^2T_1$
   D. $^1T_0 \times ^2T_1 \times ^3T_2$
   _Why:_ The forward kinematics for a multi-link robotic arm is achieved through the composition of homogeneous transforms. To find the transformation from the base frame (frame 0) to the end-effector (frame 3), one must multiply the sequence of transformations associated with each link: $^0T_3 = ^0T_1 \times ^1T_2 \times ^2T_3$ (Lecture-Slides (1), p.137; Lecture-Slides (1), p.138).  _Evidence:_ Lecture-Slides (1), p.136-138

**20. [Homogeneous Transformations in Robotics / analyze]** A robotic arm consists of a chain of links where frame 0 is the base, and frames 1, 2, and 3 represent subsequent joints/links. If you are given the individual transformation matrices $^0T_1$, $^1T_2$, and $^2T_3$ representing the relationship between each successive pair of frames, how would you mathematically determine the transformation from the base frame (0) to the end-effector frame (3)?
   A. By calculating the product of the matrices in reverse order: $^2T_3 \times ^1T_2 \times ^0T_1$
   B. $^0T_3 = ^0T_1 \times ^1T_2 \times ^2T_3$ (correct)
   C. $^0T_3 = ^0T_1 + ^1T_2 + ^2T_3$
   D. $^0T_3 = ^3T_2 \times ^2T_1 \times ^1T_0$
   _Why:_ The transformation from the base frame to the end-effector is found through the composition of homogeneous transforms. According to the provided materials, the forward kinematics for a multi-link arm is calculated by multiplying the successive transformation matrices in order: $^0T_3 = ^0T_1 \times ^1T_2 \times ^2T_3$ (Lecture-Slides (1), p.137; Lecture-Slides (1), p.138). The other options represent incorrect mathematical operations like addition or incorrect ordering of the transformation chain.  _Evidence:_ Lecture-Slides (1), p.136-138

**21. [Jacobian Matrices & Vector Representation / apply]** Suppose you are given a representation vector $x = [x_P, x_R]^T$, where $x_P$ is a position component and $x_R$ is an orientation component. If the relationship between the derivative of this representation $\dot{x}$ and the generalized velocities $\dot{q}$ is expressed as $\dot{x} = J_x(q) \dot{q}$, and you know that the Jacobian can be decomposed into a transformation matrix $E(x)$ and a base Jacobian $J_0(q)$, how would you calculate the full Jacobian $J_x(q)$?
   A. By calculating the sum of the transformation matrix $E(x)$ and the base Jacobian $J_0(q)$
   B. By multiplying the transformation matrix $E(x)$ by the base Jacobian $J_0(q)$ (correct)
   C. By taking the partial derivative of $E(x)$ with respect to $J_0(q)$
   D. By dividing the transformation matrix $E(x)$ by the base Jacobian $J_0(q)$
   _Why:_ The Jacobian $J_x(q)$ for a given representation can be decomposed into the product of an error/transformation matrix $E(x)$ and a base Jacobian $J_0(q)$, following the formula $J_x(q) = E(x) J_0(q)$ (Lecture-Slides (1), p.202; Lecture-Slides (1), p.208).  _Evidence:_ Lecture-Slides (1), p.208-209

**22. [Jacobian Matrices & Vector Representation / analyze]** Given a representation $x$ composed of components $x_P$ and $x_R$, which of the following correctly describes how the Jacobian matrix $J_x(q)$ can be decomposed when relating the derivative $\dot{x}$ to the generalized velocities $\dot{q}$?
   A. The Jacobian $J_x(q)$ is determined solely by the partial derivatives of $x_P$ with respect to the generalized coordinates $q$.
   B. The Jacobian $J_x(q)$ can be expressed as the product of an error/transformation matrix $E(x)$ and a base Jacobian $J_0(q)$. (correct)
   C. The Jacobian $J_x(q)$ is calculated by summing the individual components of the transformation matrix $E(x)$ with the derivatives of $q$.
   D. The Jacobian $J_x(q)$ is defined as the inverse of the product between the transformation matrix $E(x)$ and the base Jacobian $J_0(q)$.
   _Why:_ According to the provided material, when a representation $x$ is composed of components $x_P$ and $x_R$, the relationship between the derivative of the representation ($\dot{x}$) and the derivative of the generalized coordinates ($\dot{q}$) is $\dot{x} = J_x(q) \dot{q}$. This Jacobian matrix $J_x(q)$ can be decomposed into the product of an error/transformation matrix $E(x)$ and a base Jacobian $J_0(q)$, formulated as $J_x(q) = E(x) J_0(q)$ (Lecture-Slides (1), p.202; Lecture-Slides (1), p.208). The other options are incorrect because the decomposition is a product, not an inverse or a sum, and it involves both $E(x)$ and $J_0(q)$, not just the partial derivatives of $x_P$.  _Evidence:_ Lecture-Slides (1), p.201-202; Lecture-Slides (1), p.208-209

**23. [Robot Motion Control & Architecture / understand]** In the functional architecture of an autonomous mobile robot, which module is responsible for receiving a path from the cognition module and executing physical action in the real world environment?
   A. Motion Control (correct)
   B. Localization
   C. Perception
   D. Cognition
   _Why:_ The Motion Control module receives a 'Path' from the Cognition module and sends an arrow back to the Real World Environment, representing physical action or movement (Lecture-Slides (1), p.461; Lecture-Slides (1), p.579). Localization receives data from Perception to provide position information (Lecture-Slides (1), p.461), and Perception receives input from the environment to create models for localization (Lecture-Slides (1), p.461). Cognition is the module that outputs the path to the control module (Lecture-Slides (1), p.461).  _Evidence:_ Lecture-Slides (1), p.461-462; Lecture-Slides (1), p.579-580

**24. [Robot Motion Control & Architecture / apply]** An engineer is designing a system for a robot to execute a specific path by following predefined trajectories. Which of the following best describes the primary objective and a characteristic difficulty of the kinematic controller being implemented?
   A. The controller aims to follow a trajectory described by its position and/or velocity profiles as a function of time, though the execution is difficult because mobile robots are MIMO and non-holonomic systems. (correct)
   B. The controller accounts for system dynamics to ensure the position profile is followed, but it faces challenges due to the non-holonomic nature of the robot.
   C. The controller focuses on minimizing energy during path execution while managing the difficulty of the robot's fixed base and structured environment.
   D. The controller outputs a global map to the cognition module, despite the difficulty arising from the robot's high load capacity and speed.
   _Why:_ The objective of a kinematic controller is to follow a trajectory described by its position and/or velocity profiles as a function of time (Lecture-Slides (1), p.462). However, motion control is not straightforward because mobile robots are typically non-holonomic and MIMO systems (Lecture-Slides (1), p.462). The other options are incorrect because: most controllers do not consider the dynamics of the system (Lecture-Slides (1), p.462); industrial robots have fixed bases, whereas mobile robots are being discussed here (Lecture-Slides (1), p.10); and the output of localization to cognition is a position/global map, not a controller output (Lecture-Slides (1), p.461).  _Evidence:_ Lecture-Slides (1), p.461-462; Lecture-Slides (1), p.579-580; Lecture-Slides (1), p.9-15

**25. [Laser Range Sensors & TOF / remember]** Which of the following statements regarding the uncertainty of range estimates in laser range sensors is correct?
   A. The uncertainty increases as the received signal amplitude increases.
   B. The uncertainty is inversely proportional to the square of the received signal amplitude. (correct)
   C. Dark, distant objects provide more accurate range estimates than closer, brighter objects.
   D. The uncertainty depends solely on the propagation speed of the electromagnetic wave.
   _Why:_ The uncertainty of the range estimate (phase/time estimate) is inversely proportional to the square of the received signal amplitude. This means that as the signal amplitude increases, the uncertainty decreases; conversely, dark or distant objects produce less accurate estimates because they do not produce such good signals (Lecture-Slides (1), p.545).  _Evidence:_ Lecture-Slides (1), p.542-545

**26. [Map Representation & Topological Decomposition / understand]** In a topological decomposition of an environment, what do the nodes and edges represent?
   A. nodes represent connectivity and edges represent locations
   B. nodes represent locations and edges represent connectivity (correct)
   C. nodes represent geometric boundaries and edges represent distances
   D. nodes represent obstacles and edges represent free space
   _Why:_ In topological decomposition, nodes are used to represent specific locations, while edges are used to represent the connectivity between those locations (Lecture-Slides (1), p.694).  _Evidence:_ Lecture-Slides (1), p.694-697

**27. [Feature Extraction & Object Recognition / understand]** When using an Inverted File system to enable efficient object or scene recognition, how is the relationship between the vocabulary tree and the database maintained?
   A. The feature extraction process maps points from an image into a high-dimensional descriptors space
   B. Each node in the tree is associated with a list of images containing an instance of that node (correct)
   C. The system compares smoothed RGB histograms against a database for place recognition
   D. Geometric verification via RANSAC is used to check if features are spatially consistent
   _Why:_ In an Inverted File system used for efficient recognition, each node within the tree is associated with a list of images that contain an instance of that particular node (Lecture-Slides (1), p.589). The other options are incorrect because: mapping points into a descriptors space refers to the transformation of keypoints into numerical descriptors (Lecture-Slides (1), p.590); comparing smoothed histograms is an earlier approach to place recognition (Lecture-Slides (1), p.613); and RANSAC is used for geometric verification when spatial relationships are needed, not for defining the Inverted File system structure (Lecture-Slides (1), p.612).  _Evidence:_ Lecture-Slides (1), p.587-590; Lecture-Slides (1), p.610-611; Lecture-Slides (1), p.612-615

**28. [Feature Extraction & Object Recognition / apply]** When performing object recognition using a 'Bag of Words' approach, what is a significant limitation regarding how features are organized within the image?
   A. The technique cannot identify if the same features are present in both the scene and the object.
   B. The method relies on 1D histograms that fail to capture color information like Hue or Saturation.
   C. The visual vocabulary captures appearance but ignores the spatial relationships between the features. (correct)
   D. The approach is unable to handle large databases containing millions of images.
   _Why:_ The 'Bag of Words' technique uses a visual vocabulary that holds appearance information (the presence of certain visual words) but discenders the spatial relationships between those features. This means two images with the same features shuffled around in the image will be considered a 100% match (Lecture-Slides (1), p.612). The other options are incorrect because: the technique is specifically used to find if keypoints from an object are present in a scene (Lecture-Slides (1), p.582); color information like Hue/Saturation is part of image histogram approaches, not necessarily the limitation of BoW itself (Lecture-Slides (1), p.613); and the system can be scaled using techniques like hierarchical clustering and Inverted Files to handle millions of images (Lecture-Slides (1), p.589).  _Evidence:_ Lecture-Slides (1), p.612-615; Lecture-Slides (1), p.581-586; Lecture-Slides (1), p.587-590

**29. [Camera Models and Light Propagation / understand]** When using a lens to approximate the pinhole camera model, how does the deviation from the ideal model behave as a beam passes further from the optical center?
   A. The deviation increases as a beam passes further from the optical center. (correct)
   B. The ray from the object point to the image point is not necessarily a straight line.
   C. Rays from an object point intersect at a single point regardless of their distance from the center.
   D. An aperture is used to increase the amount of usable light reaching the sensor.
   _Why:_ The lens model is an approximation where the corresponding point on the object, the image, and the center of the lens should lie on one line; however, the further a beam passes from the center of the lens, the larger the error becomes (1- Camera Basics and Light Propagation, p.39). The other options are incorrect because: while the pinhole model assumes rays are straight lines (1- Camera Basics and Light Propagation, p.41), the deviation increases with distance from the center; the lens approximation does not require rays from an object point to intersect at a single point in practice, though it is an assumption of the pinhole model (1- Camera Basics and Light Propagation, p.41); and while an aperture is used, its use involves a trade-off where it limits the usable light to reduce error (1- Camera Basics and Light Propagation, p.39).  _Evidence:_ 1- Camera Basics and Light Propagation , p.39-42; 1- Camera Basics and Light Propagation , p.43-44
