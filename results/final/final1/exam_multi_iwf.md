# exam_multi_iwf

**1. [Camera Sensor & Light Properties / remember]** What is the relationship between light intensity and photons as captured by a camera sensor?
   A. Intensity is proportional to the number of photons reaching the sensor pixel (correct)
   B. Intensity is determined by the wavelength of the incoming photons
   C. Intensity is inversely proportional to the number of photons reaching the sensor pixel
   D. Intensity is independent of the number of photons reaching the sensor pixel
   _Why:_ The intensity of light is directly proportional to the number of photons that reach the sensor (pixel) during the exposure time. Each pixel acts as a photon counter, where larger values indicate more photons were received. The other options are incorrect because intensity depends on the count of photons, not just wavelength or being independent of them, and it is proportional rather than inversely proportional to the photon count.  _Evidence:_ 1- Camera Basics and Light Propagation , p.70-74

**2. [Image Formation & Artifacts / understand]** When performing demosaicing to obtain RGB values for all pixels, where are interpolation errors most likely to manifest in the resulting image?
   A. In areas of uniform color
   B. Around edges (correct)
   C. In the luminance component
   D. Within the camera's aperture
   _Why:_ Demosaicing involves interpolating missing color values to complete the RGB information for each pixel. This process of interpolation inherently leads to errors, which typically occur around edges in the image (1- Camera Basics and Light Propagation , p.16).  _Evidence:_ 1- Camera Basics and Light Propagation , p.15-17

**3. [Image Formation & Artifacts / apply]** A digital image undergoes a demosaicing process to recover full RGB values from a single-layer sensor. If you are inspecting the resulting image for quality, where would you most likely expect to observe interpolation errors?
   A. In areas of uniform color with no intensity changes
   B. Around sharp edges within the scene (correct)
   C. In the shadows of the image
   D. At the center of the image plane
   _Why:_ Demosaicing is the process of interpolating missing color values to obtain RGB values for all pixels (1- Camera Basics and Light Propagation , p.15). This interpolation naturally leads to errors, which typically occur around edges in the image (1- Camera Basics and Light Propagation , p.16).  _Evidence:_ 1- Camera Basics and Light Propagation , p.15-17

**4. [Pinhole Camera Model & Optics / remember]** Which of the following is one of the three fundamental assumptions made in the pinhole camera model?
   A. The speed of light varies depending on the material used in the lens
   B. All rays from an object point intersect in a single point (correct)
   C. Every pixel in the sensor acts as a photon counter
   D. Light travels along the path that requires the most time
   _Why:_ The pinhole camera model relies on three specific assumptions: all rays from an object point intersect in a single point, all image points lie on a plane, and the ray from the object point to the image point is a straight line (1- Camera Basics and Light Propagation , p.41). The other options are incorrect because: light speed variation is a property of geometric optics rather than a pinhole assumption (1- Camera Basics and Light Propagation , p.30); pixels acting as photon counters describes how sensors work (1- Camera Basics and Light Propagation , p.72); and light actually travels along the fastest path (1- Camera Basics and Light Propagation , p.30).  _Evidence:_ 1- Camera Basics and Light Propagation , p.39-42; 1- Camera Basics and Light Propagation , p.30-34; 1- Camera Basics and Light Propagation , p.70-74

**5. [Pinhole Camera Model & Optics / analyze]** When using a lens to approximate a pinhole camera model, what is the primary consequence of allowing light rays to pass further away from the center of the lens?
   A. The image becomes sharper due to increased photon counts on the sensor.
   B. The image scale increases relative to the object size.
   C. An increase in imaging error occurs. (correct)
   D. The exposure time required for a clear image decreases.
   _Why:_ According to the pinhole camera approximation using a lens, the further away a beam passes from the center of the lens, the larger the error becomes (1- Camera Basics and Light Propagation , p.39). Increasing photon counts or decreasing exposure time are related to aperture size and sensitivity but do not describe the specific consequence of ray deviation from the optical center (1- Camera Basics and Light Propagation , p.37, p.72).  _Evidence:_ 1- Camera Basics and Light Propagation , p.39-42

**6. [Light Propagation Models / remember]** Which of the following is one of the three models used in physics to describe light propagation?
   A. Wave optics based on Maxwell’s equations (correct)
   B. The pinhole camera model approximation
   C. The exposure triangle principle
   D. The additive color model
   _Why:_ According to the provided text, there are three specific models to describe light propagation in physics: Geometric or ray optics, Wave optics based on Maxwell’s equations, and Particle/quantum optics based on the wave–particle duality (1- Camera Basics and Light Propagation , p.27). The pinhole camera model is a model for cameras, not a physical model for light propagation (1- Camera Basics and Light Propagation , p.40). The exposure triangle refers to settings like exposure time, aperture, and ISO (1- Camera Basics and Light Propagation , p.72). The additive color model refers to using red, green, and blue bands for imaging (1- Camera Basics and Light Propagation , p.65).  _Evidence:_ 1- Camera Basics and Light Propagation , p.27-29

**7. [Homogeneous Coordinates Conversion / apply]** A point is represented in 4D homogeneous coordinates by the vector [4, 8, 12, 2]^T. What are its corresponding 3D Euclidean coordinates?
   A. [4, 8, 12]^T
   B. [2, 4, 6]^T (correct)
   C. [0.5, 1, 1.5]^T
   D. [8, 16, 24]^T
   _Why:_ To convert from homogeneous coordinates [U, V, W, T]^T to Euclidean coordinates, you must divide the first three components by the fourth component (T), as shown in the transformation $\begin{bmatrix} U/T \\ V/T \\ W/T \end{bmatrix}$ (2- Homogeneous Coordinates, p.20). Dividing each element of [4, 8, 12, 2]^T by 2 results in [2, 4, 6]^T. The other options are incorrect because they either fail to perform the division (the original components), divide by a different value, or incorrectly scale the vector.  _Evidence:_ 2- Homogeneous Coordinates, p.19-20

**8. [Homogeneous Coordinates Conversion / analyze]** Given a point represented by the homogeneous 4D vector $\mathbf{X} = [6, 12, 18, 3]^T$, which of the following correctly describes its transformation into Euclidean space?
   A. The resulting 3D Euclidean vector is $[2, 4, 6]^T$. (correct)
   B. The resulting 3D Euclidean vector is $[6/3, 12/3, 18/3, 1]^T$.
   C. The resulting 3D Euclidean vector is $[6, 12, 18]^T$.
   D. The resulting 3D Euclidean vector is $[2, 4, 6, 1]^T$.
   _Why:_ To transform a 4-element homogeneous vector $\mathbf{X} = [U, V, W, T]^T$ into its corresponding 3D Euclidean vector, one must divide the first three components by the fourth component ($T$) to produce a 3-element vector $[U/T, V/T, W/T]^T$. In this case, dividing $6, 12,$ and $18$ by $3$ yields $[2, 4, 6]^T$. The option representing the normalized homogeneous vector $[6/3, 12/3, 18/3, 1]^T$ is still in a 4-dimensional homogeneous form, not the final Euclidean space. The option $[6, 12, 18]^T$ fails to perform the necessary division by $T$, and $[2, 4, 6, 1]^T$ remains a 4-dimensional vector.  _Evidence:_ 2- Homogeneous Coordinates, p.19-20

**9. [Projective Geometry & Vanishing Points / understand]** In the context of perspective projection, how is a set of parallel lines represented when they are projected onto a 2D plane?
   A. Parallel lines maintain their parallel property but change in length relative to distance.
   B. All such lines intersect at a single vanishing point. (correct)
   C. The angle between these lines changes such that they no longer share a common direction.
   D. These lines are transformed into perpendicular lines at the horizon.
   _Why:_ According to the principles of perspective projection, while straight lines remain straight, parallel lines may not remain parallel in the projection; instead, all projected parallel lines intersect at a specific vanishing point (2- Homogeneous Coordinates, p.7, p.8, p.9). The other options are incorrect because: parallel lines do not stay parallel (2- Homogeneous Coordinates, p.7); the direction/vanishing point is unique to those lines and does not imply they become perpendicular (2- Homogeneous Coordinates, p.9); and while size is inversely proportional to distance, the fundamental property of parallel lines in this context is their convergence at a vanishing point (2- Homogeneous Coordinates, p.6).  _Evidence:_ 2- Homogeneous Coordinates, p.6-8; 2- Homogeneous Coordinates, p.9-13

**10. [Projective Geometry & Vanishing Points / apply]** Given a set of railroad tracks that are physically parallel to each other in the 3D world, how will they appear when viewed through a pinhole camera using perspective projection?
   A. The tracks will remain parallel in the image.
   B. The tracks will intersect at a vanishing point. (correct)
   C. The tracks will maintain their original distance from one another.
   D. The tracks will become curved lines in the image.
   _Why:_ In perspective projection (such as that produced by a pinhole camera), parallel lines are not necessarily mapped to parallel lines; instead, all mapped parallel lines intersect at a specific vanishing point, which represents their 'point at infinity' (2- Homogeneous Coordinates, p.7, p.8, p.9). The tracks do not remain parallel in the image (2- Homogeneous Coordinates, p.7), they do not maintain their distance because the camera is not length-preserving (2- Homogeneous Coordinates, p.6), and the transformation is line-preserving, meaning straight lines stay straight rather than becoming curved (2- Homogeneous Coordinates, p.6, p.7).  _Evidence:_ 2- Homogeneous Coordinates, p.6-8; 2- Homogeneous Coordinates, p.9-13; 2- Homogeneous Coordinates, p.23-28

**11. [2D Transformations & Line Equations / apply]** A transformation is applied to a set of parallel lines such that they are no longer parallel and instead intersect at a specific vanishing point. Which type of 3D transformation is being applied?
   A. An affine transformation
   B. A projective transformation (correct)
   C. A similarity transformation
   D. A rigid body transformation
   _Why:_ The presence of a vanishing point where previously parallel lines intersect is a characteristic feature of projective transformations. According to the provided information, the three parameters in the projective part of a transformation are the reason that parallel lines may not stay parallel (2- Homogeneous Coordinates, p.31). In contrast, affine transformations are defined as transformations where parallel lines remain parallel (2- Homogeneous Coordinates, p.30), and similarity or rigid body transformations are subsets of these that also preserve certain geometric properties like angles or distances.  _Evidence:_ 2- Homogeneous Coordinates, p.29-32

**12. [2D Transformations & Line Equations / analyze]** If a transformation is applied to a set of parallel lines such that they no longer remain parallel and instead intersect at a vanishing point, which of the following best describes the nature of this transformation?
   A. It is an affine transformation because it is not angle-preserving.
   B. It is a similarity transformation due to the presence of scaling parameters.
   C. It is a projective transformation because of its three additional parameters. (correct)
   D. It is a rigid body transformation because it preserves the distance between points.
   _Why:_ A projective transformation is characterized by the fact that parallel lines may not stay parallel; this behavior is caused by the 3 parameters that constitute the 'projective part' of the transformation (2- Homogeneous Coordinates, p.31). An affine transformation preserves parallelism even if it is not angle-preserving (2- Homogeneous Coordinates, p.30). A similarity transformation includes scaling but still maintains properties like angle preservation or parallel line preservation depending on context, but specifically, it is the projective part that leads to the loss of parallelism (2- Homogeneous Coordinates, p.30, p.31). A rigid body transformation only involves translation and rotation, which does not account for the convergence of parallel lines at a vanishing point (2- Homogeneous Coordinates, p.29).  _Evidence:_ 2- Homogeneous Coordinates, p.29-32; 2- Homogeneous Coordinates, p.9-13

**13. [Points and Lines at Infinity / understand]** In the context of projective geometry and homogeneous coordinates, which of the following is true regarding parallel lines?
   A. Parallel lines can only be represented using infinite coordinates.
   B. Every direction has exactly one vanishing point that depends on the line's position.
   C. All parallel lines meet at a single point at infinity. (correct)
   D. In Euclidean geometry, parallel lines have no intersection point.
   _Why:_ In projective geometry, all parallel lines meet at one point at infinity (2- Homogeneous Coordinates, p.57; 2- Homogeneous Coordinates, p.58). While it is true that parallel lines have no intersection in the Euclidean plane, this is a property of Euclidean geometry and does not describe the specific behavior within the context of projective geometry requested. Furthermore, while every direction has exactly one vanishing point (2- Homogeneous Coordinates, p.9), the vanishing point is defined as the 'point at infinity' for those parallel lines, rather than being dependent on the line's position within that direction. Finally, points at infinity can be explicitly modeled using finite coordinates (2- Homogeneous Coordinates, p.11; 2- Homogeneous Coordinates, p.55).  _Evidence:_ 2- Homogeneous Coordinates, p.9-13; 2- Homogeneous Coordinates, p.58-60; 2- Homogeneous Coordinates, p.53-57

**14. [Camera Extrinsics & Intrinsics / remember]** Which of the following best describes the role of intrinsic parameters in a camera model?
   A. They define the translation between the origin of the world coordinate system and the camera coordinate system.
   B. They represent the process of projecting points from the camera coordinate system to the sensor. (correct)
   C. They define the rotation matrix $R$ with components $\omega, \phi, \text{and } \kappa$.
   D. They determine the position of the center of projection in the world coordinate system.
   _Why:_ Intrinsic parameters are defined as the process of projecting points from the camera coordinate system to the sensor (3- Camera Parameters Extrinsics and Intrinsic, p.18). Translation between the world and camera coordinate systems is part of extrinsic parameters (3- Camera Parameters Extrinsics and Intrinsic, p.15), as is the rotation matrix $R$ (3- Camera Parameters Extrinsics and Intrinsic, p.62). The center of projection is also associated with extrinsic parameters (3- Camera Parameters Extrinsics and Intrinsic, p.14).  _Evidence:_ 3- Camera Parameters Extrinsics and Intrinsic, p.14-18; 3- Camera Parameters Extrinsics and Intrinsic, p.67-68; 3- Camera Parameters Extrinsics and Intrinsic, p.58-62

**15. [Camera Calibration & Mapping / understand]** In the context of camera calibration matrices, which of the following best describes the relationship between a camera's intrinsic parameters and its classification?
   A. A camera is considered calibrated if its intrinsic parameters are unknown
   B. A camera is considered metric if its intrinsic parameters are known and remain constant (correct)
   C. The process of camera calibration is used to determine the extrinsic parameters
   D. An ideal camera model is characterized by having more parameters than a Euclidean camera model
   _Why:_ A camera is called metric if its intrinsics are known and do not change (3- Camera Parameters Extrinsics and Intrinsic, p.70). The other options are incorrect because: a camera is considered calibrated if the intrinsics are known, whereas it is uncalibrated if they are unknown (3- Camera Parameters Extrinsics and Intrinsic, p.70); the process of camera calibration is specifically the process of obtaining the intrinsics (3- Camera Parameters Extrinsics and Intrinsic, p.70); and an ideal camera model has 7 parameters, whereas a Euclidean camera model has 9 parameters (3- Camera Parameters Extrinsics and Intrinsic, p.69).  _Evidence:_ 3- Camera Parameters Extrinsics and Intrinsic, p.69-70

**16. [Camera Calibration & Mapping / apply]** A researcher is working with a camera model where the intrinsic parameters are fully known and remain constant over time. Based on this specific configuration, how should this camera be classified?
   A. uncalibrated camera
   B. metric camera (correct)
   C. affine camera
   D. ideal camera
   _Why:_ A camera is called a metric camera if its intrinsic parameters are known and do not change (3- Camera Parameters Extrinsics and Intrinsic, p.70). An uncalibrated camera refers to a case where intrinsics are unknown (3- Camera Parameters Extrinsics and Intrinsic, p.70).  _Evidence:_ 3- Camera Parameters Extrinsics and Intrinsic, p.69-70

**17. [Robotic Kinematics & DH Parameters / apply]** A robotic manipulator has a four-joint chain where the first three joints are revolute and the fourth joint is prismatic, with a translation occurring along the $x_2$ axis. Based on this configuration, which of the following describes the variable parameter for the fourth joint?
   A. The joint angle $\theta_4$
   B. The link offset $d_4$ (correct)
   C. The link length $a_4$
   D. The link twist $\alpha_4$
   _Why:_ In a robotic manipulator, the variable parameter depends on the type of joint. For a prismatic joint, the variable parameter is the link offset ($d_i$) (Lecture-Slides (1), p.143). In the provided example of a four-joint chain where the fourth joint is prismatic and involves translation along an axis (Lecture-Slides (1), p.169), $d_4$ would be the parameter containing the variable $q_4$ (Lecture-Slides (1), p.170). A revolute joint would instead have a variable joint angle $\theta_i$ (Lecture-Slides (1), p.143).  _Evidence:_ Lecture-Slides (1), p.142-143; Lecture-Slides (1), p.168-169; Lecture-Slides (1), p.170-171

**18. [Robotic Kinematics & DH Parameters / analyze]** Based on the Denavit-Hartenberg parameterization principles, if a robotic manipulator contains a prismatic joint at link $i$, which of the following best describes its impact on the DH parameters?
   A. The joint angle $\theta_i$ becomes the variable parameter.
   B. The link twist $\alpha_i$ becomes the variable parameter.
   C. The link offset $d_i$ becomes the variable parameter. (correct)
   D. The link length $a_i$ becomes the variable parameter.
   _Why:_ In the Denavit-Hartenberg convention, the type of joint determines which parameter is variable. For a prismatic joint, the link offset $d_i$ is the variable parameter (Lecture-Slides (1), p.143). Conversely, for a revolute joint, the joint angle $\theta_i$ is the variable parameter (Lecture-Slides (1), p.143).  _Evidence:_ Lecture-Slides (1), p.142-143

**19. [Homogeneous Transformations in Robotics / apply]** A robotic arm consists of three successive links with coordinate frames {0}, {1}, {2}, and {3}. If you need to determine the position and orientation of the end-effector (frame 3) relative to the base (frame 0), which matrix multiplication correctly represents this transformation?
   A. ${}^0T_3 = {}^0T_1 \times {}^1T_2 \times {}^2T_3$ (correct)
   B. ${}^0T_3 = {}^3T_2 \times {}^2T_1 \times {}^1T_0$
   C. ${}^0T_3 = {}^3T_0 \times {}^2T_1 \times {}^1T_2$
   D. ${}^0T_3 = {}^0T_3 \times {}^1T_2 \times {}^2T_1$
   _Why:_ To find the transformation from the base (frame 0) to the end-effector (frame 3), you must compose the individual transformations of each link in sequence. The correct composition is ${}^0T_3 = {}^0T_1 \times {}^1T_2 \times {}^2T_3$, as shown in the forward kinematics derivation (Lecture-Slides (1), p.137 and Lecture-Slides (1), p.138). The other options represent incorrect orders of multiplication or incorrect frame relationships.  _Evidence:_ Lecture-Slides (1), p.136-138

**20. [Homogeneous Transformations in Robotics / analyze]** Given a sequence of coordinate frames where frame $B$ is expressed relative to frame $A$ via ${}^A_BT$ and frame $C$ is expressed relative to frame $B$ via ${}^B_CT$, which mathematical relationship correctly represents the transformation from frame $C$ directly to frame $A$?
   A. ${}^A_CT = {}^A_BT \times {}^B_CT$ (correct)
   B. ${}^A_CT = {}^B_CT \times {}^A_BT$
   C. ${}^C_AT = {}^A_BT \times {}^B_CT$
   D. ${}^B_CT = {}^A_BT \times {}^A_CT$
   _Why:_ The composition of homogeneous transformations allows for the calculation of a transformation between non-adjacent frames by multiplying the intermediate transformations in sequence. As shown in the transform equation diagrams, the transformation from frame $C$ to frame $A$ (expressed in $A$) is found by ${}^A_CT = {}^A_BT \times {}^B_CT$ (Lecture-Slides (1)). The other options represent incorrect order of multiplication or incorrect mapping of the frames.  _Evidence:_ Lecture-Slides (1), p.136-138

**21. [Jacobian Matrices & Differential Motion / apply]** A robotic manipulator has its end effector position defined by the functions $x = f_1(q_1, \text{...}, q_n)$ and $y = f_2(q_1, \text{...}, q_n)$. If you are calculating the differential change in the vertical position $\delta y$ using a Jacobian matrix approach, which of the following correctly represents the structure of the partial derivatives for the $y$ component?
   A. A column vector containing the partial derivatives $\frac{\partial y}{\partial q_1}, \dots, \frac{\partial y}{\partial q_n}$
   B. A row vector containing the partial derivatives $\frac{\partial y}{\partial q_1}, \dots, \frac{\partial y}{\partial q_n}$ (correct)
   C. A scalar value representing the sum of all partial derivatives $\sum \frac{\partial y}{\partial q_i}$
   D. A single derivative component $\frac{\partial y}{\partial q_i}$ for a specific joint $i$
   _Why:_ The Jacobian matrix relates variations in generalized coordinates $\delta q$ to variations in the output vector $\delta x$. For any component of the output (such as $y$), the corresponding row in the Jacobian matrix is a row vector composed of the partial derivatives of that component with respect to each generalized coordinate: $J_v = [\frac{\partial x_P}{\partial q_1} \dots \frac{\partial x_P}{\partial q_n}]$ (Lecture-Slides (1), p.234). Therefore, the entry for $\delta y$ is a row vector of its partial derivatives with respect to all $q_i$. The other options are incorrect because the Jacobian component for a single output dimension is not a column vector (which would imply a different dimensionality for $\delta x$), not a simple sum, and not limited to just one specific joint.  _Evidence:_ Lecture-Slides (1), p.234

**22. [Jacobian Matrices & Differential Motion / analyze]** If a robot's task space is represented by a vector $x$ composed of position $x_P$ and rotation $x_R$, which of the following best describes the relationship between the Jacobian matrix $J_x(q)$ and its constituent parts?
   A. The Jacobian $J_x(q)$ is an additive combination of a transformation matrix $E(x)$ and a base Jacobian $J_0(q)$.
   B. The Jacobian $J_x(q)$ is derived by multiplying an error or transformation matrix $E(x)$ by a base Jacobian $J_0(q)$. (correct)
   C. The Jacobian $J_x(q)$ is composed of two independent sub-matrices $J_v$ and $J_w$ that do not depend on the transformation $E(x)$.
   D. The Jacobian $J_x(q)$ is determined solely by the time derivative of the generalized coordinates $\dot{q}$ without regard to the representation $x$.
   _Why:_ According to the provided documentation, for a representation $x$ composed of components $x_P$ and $x_R$, the Jacobian $J_x(q)$ can be expressed as the product of an error/transformation matrix $E(x)$ and a base Jacobian $J_0(q)$, formulated as $J_x(q) = E(x) J_0(q)$ (Lecture-Slides (1), p.202). The other options are incorrect because: additive combination is not the relationship described; the sub-matrices $J_v$ and $J_w$ refer to a different decomposition of the Jacobian $J$; and the Jacobian represents the mapping between variations in coordinates and variations in the representation, it is not independent of the representation.  _Evidence:_ Lecture-Slides (1), p.201-202

**23. [Robot Control & Navigation / understand]** In the context of navigating between two points, what characterizes the primary difference between behavior-based navigation and map-based navigation?
   A. Map-based navigation requires the robot to know its position at every time step, whereas behavior-based navigation can function by following rules like wall-following. (correct)
   B. Behavior-based navigation requires a pre-defined global map of the environment to avoid obstacles.
   C. Map-based navigation relies on detecting goal locations through environmental cues without needing to know the robot's current position.
   D. Behavior-based navigation is more accurate in all environments because it does not depend on coordinate transformations.
   _Why:_ Behavior-based navigation can work by following simple rules, such as always following the left wall, which allows for navigation without necessarily needing to know a specific location (Lecture-Slides (1), p.662). In contrast, map-based navigation assumes a known map and requires the robot to know its position at every time step (Lecture-Slides (1), p.664). Behavior-based navigation is not more accurate in all environments; it can work in some but not all (Lecture-Slides (1), p.663).  _Evidence:_ Lecture-Slides (1), p.661-665

**24. [Robot Control & Navigation / apply]** A robot is programmed to navigate an environment by always following the left wall of any obstacle it encounters. Which of the following best describes a primary limitation of this specific navigation approach?
   A. The robot will be unable to detect when it has reached its goal location. (correct)
   B. The robot cannot navigate between point A and point B without hitting obstacles.
   C. The robot's movement is restricted because it does not use map-based navigation.
   D. The robot lacks the ability to follow a pre-computed trajectory of straight lines and circles.
   _Why:_ While following the left wall (behavior-based navigation) allows for navigation without hitting obstacles, it presents the challenge of how to detect that the goal has been reached (Lecture-Slides (1), p.662). The other options are incorrect because: behavior-based navigation can avoid obstacles (p.662), it does not inherently prevent map-based navigation from being used for other tasks (p.664), and the method of following a wall is distinct from the specific task of pre-computing smooth trajectories like Dubins car paths (p.463).  _Evidence:_ Lecture-Slides (1), p.661-665

**25. [Sensors (Laser/Lidar) / remember]** Which of the following best describes the operational characteristics of a LIDAR (Laser range finder) compared to an ultrasonic sensor?
   A. LIDAR uses acoustic waves for medium-range distance measurement, while ultrasonic sensors use electromagnetic waves.
   B. LIDAR utilizes electromagnetic waves and is capable of measuring distances in nanoseconds, whereas ultrasonic sensors utilize sound waves. (correct)
   C. LIDAR operates at a much lower frequency due to the speed of light, while ultrasonic sensors have a higher update rate.
   D. LIDAR is primarily used for short-range depth measurement in oceans, while ultrasonic sensors are used for long-range metallic targets.
   _Why:_ LIDAR (Light Detection and Ranging) uses electromagnetic waves (specifically laser pulses) to measure distance via time of flight, and because electromagnetic signals travel at approximately 0.3 m/ns, the measurement time for a 3-meter distance is around 10 ns (Lecture-Slides (1), p.479; Lecture-Slides (1), p.534). In contrast, ultrasonic sensors use the propagation of sound waves (0.3 m/ms), which would take approximately 10 ms for a 3-meter distance (Lecture-Slides (1), p.534). The other options are incorrect because RADAR is used for long-range metallic targets rather than LIDAR (Lecture-Slides (1), p.479), ultrasonic sensors use sound rather than electromagnetic waves (Lecture-Slides (1), p.533), and the speed of light allows for much faster measurement times, not lower frequencies (Lecture-Slides (1), p.534).  _Evidence:_ Lecture-Slides (1), p.531-534; Lecture-Slides (1), p.538-541

**26. [Map Representation & Topology / understand]** In a topological decomposition of a map, what do the nodes and edges primarily represent?
   A. Nodes represent connectivity while edges represent location
   B. Nodes represent locations while edges represent connectivity (correct)
   C. Nodes represent distances while edges represent locations
   D. Nodes represent obstacles while edges represent free space
   _Why:_ In topological decomposition, nodes are used to represent specific locations and edges are used to represent the connectivity between those locations (Lecture-Slides (1), p.694).  _Evidence:_ Lecture-Slides (1), p.694-697

**27. [Map Representation & Topology / analyze]** When comparing different levels of environmental modeling features, which of the following best analyzes the trade-off between data volume and information distinctiveness?
   A. High-level features, such as landmarks like the Eiffel Tower, provide low data volume but high distinctiveness, though they may lack sufficient information for complete mapping. (correct)
   B. Low-level features, such as lines or geometric shapes, offer the highest level of distinctiveness while maintaining a large volume of raw sensor data.
   C. Raw sensor data, such as grayscale images, provides high distinctiveness through a large volume of individual values, making it easy to filter useful information.
   D. High-level features provide the most complete environmental modeling because they retain all acquired information with minimal ambiguity.
   _Why:_ According to the lecture slides, environmental modeling involves a trade-off: High-level features (e.g., doors, cars, Eiffel Tower) have low volume of data and high distinctiveness, but they filter out useful information and may not provide enough information for full modeling (Lecture-Slides (1), p.688). Low-level features (e.g., lines) have medium volume and average distinctiveness (Lecture-Slides (1), p.688). Raw sensor data has a large volume of data but low distinctiveness due to the nature of individual values (Lecture-Slides (1), p.688).  _Evidence:_ Lecture-Slides (1), p.688-693

**28. [Feature Extraction & Recognition / understand]** In the context of efficient object or scene recognition within a large database, how is a Vocabulary Tree constructed and utilized?
   A. The tree is built by using an Inverted File system to associate each node with a list of images containing that specific instance. (correct)
   B. The tree is constructed by mapping spatial image features directly into a high-dimensional descriptors space.
   C. The tree is created by clustering all individual descriptors from the entire database into a single flat layer of visual words.
   D. The tree is used to trace paths from specific feature annotations in a test image back to a black diamond root node.
   _Why:_ To achieve efficient recognition in databases containing millions of images, a Vocabulary Tree is built via hierarchical clustering. This system uses an Inverted File system where each node in the tree is associated with a list of images that contain an instance of that node (Lecture-Slides (1), p.589). Mapping features to a descriptors space refers to the extraction process itself (Lecture-Slides (1), p.590, 592), and the hierarchical path from annotations to a root node describes the feature matching/lookup process rather than the construction of the vocabulary tree structure itself (Lecture-Slides (1), p.610, 611).  _Evidence:_ Lecture-Slides (1), p.587-590

**29. [Camera Models and Light Propagation / understand]** Based on the assumptions used in the pinhole camera and thin lens models, which of the following best describes the behavior of light rays?
   A. Light rays from a single object point intersect at various points on the image plane.
   B. The path taken by a light ray from an object point to its corresponding image point is a straight line. (correct)
   C. All rays originating from an object point must be curved to pass through the center of the lens.
   D. Light rays from different object points are forced to intersect and influence each other.
   _Why:_ The pinhole camera and thin lens models rely on specific assumptions: all rays from an object point intersect in a single point, all image points lie on a plane, and the ray between an object point and its image point is a straight line (1- Camera Basics and Light Propagation , p.41). The idea that rays from one point intersect at various points or that they must be curved contradicts the assumption of a single intersection point and straight-line paths. Additionally, according to geometric optics axioms, intersecting light rays do not influence each other (1- Camera Basics and Light Propagation , p.29).  _Evidence:_ 1- Camera Basics and Light Propagation , p.27-29; 1- Camera Basics and Light Propagation , p.39-42

**30. [Homogeneous Coordinates and Projective Geometry / apply]** A computer vision system is processing a set of points in the projective plane $\mathbb{P}^2(\mathbb{R})$. If a point is represented by the homogeneous vector $[4, 8, 2]^T$, what are its corresponding Euclidean coordinates $(x, y)$ in $\mathbb{R}^2$?
   A. (4, 8)
   B. (0.5, 1)
   C. (2, 4) (correct)
   D. (8, 4)
   _Why:_ To find the Euclidean coordinates from a homogeneous vector $[u, v, w]^T$, one must first normalize the vector by setting the third component to 1. This is done by dividing $u$ and $v$ by $w$. For the vector $[4, 8, 2]^T$, the normalized vector is $[4/2, 8/2, 2/2]^T = [2, 4, 1]^T$. The resulting Euclidean coordinates $(x, y)$ are then extracted from the first two components, yielding (2, 4). Therefore, (2, 4) is correct. The option (4, 8) incorrectly assumes no normalization was needed; (0.5, 1) incorrectly divides $w$ by the other components; and (8, 4) incorrectly performs the division by $u/v$ instead of $w$.  _Evidence:_ 2- Homogeneous Coordinates, p.23-28
