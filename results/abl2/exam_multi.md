# exam_multi

**1. [Camera Sensor & Light Properties / remember]** In a digital camera, how is light intensity related to the activity of the sensor pixels?
   A. Intensity is proportional to the number of photons reaching the pixel (correct)
   B. Intensity is determined by the size of the sensor chip alone
   C. Intensity is inversely proportional to the number of photons reaching the pixel
   D. Intensity depends only on the reflection properties of the material
   _Why:_ The intensity of light is directly proportional to the number of photons that reach the sensor pixel (1- Camera Basics and Light Propagation , p.71). While factors like material reflectivity affect light intensity (1- Camera Basics and Light Propagation , p.75) and larger sensor cells can collect more light (1- Camera Basics and Light Propagation , p.7), the fundamental relationship between intensity and the sensor's measurement is the photon count.  _Evidence:_ 1- Camera Basics and Light Propagation , p.70-74; 1- Camera Basics and Light Propagation , p.75-81; 1- Camera Basics and Light Propagation , p.4-7

**2. [Image Formation & Artifacts / understand]** In the context of image reconstruction, what is the primary consequence of the demosaicing process?
   A. It eliminates all color artifacts by using a local two-color prior.
   B. It introduces errors that typically appear around edges in the image. (correct)
   C. It allows for the interpolation of RGB values without any loss of accuracy.
   D. It provides a method to transform 3D world coordinates into 2D pixel coordinates.
   _Why:_ Demosaicing is the process of interpolating missing color values to obtain RGB values for all pixels. However, this interpolation process inevitably leads to errors, which most commonly occur around edges in the image (1- Camera Basics and Light Propagation , p.15-16). Other options are incorrect because demosaicing does not eliminate all errors (it 'obviously leads to errors'), it is a color interpolation method rather than a coordinate transformation (which is handled by camera parameters), and while methods like the local two-color prior exist, they do not prevent errors from occurring.  _Evidence:_ 1- Camera Basics and Light Propagation , p.15-17

**3. [Pinhole Camera Model & Optics / remember]** Which of the following is one of the three primary assumptions made in the pinhole camera or thin lens model?
   A. The speed of light changes depending on the material's index of refraction
   B. All image points lie on a single plane (correct)
   C. The aperture size must be large to ensure a sharp image
   D. Each pixel functions as a photon counter
   _Why:_ According to the pinhole camera model assumptions, all image points are assumed to lie on a plane (1- Camera Basics and Light Propagation , p.41). The other options describe different concepts: light speed changing with material is a property of geometric optics (1- Camera Basics and Light Propagation , p.30), a large aperture actually leads to blurry images rather than sharp ones (1- Camera Basics and Light Propagation , p.37), and while pixels do act as photon counters, this is a description of how sensors work rather than one of the three fundamental geometric assumptions of the pinhole model (1- Camera Basics and Light Propagation , p.72).  _Evidence:_ 1- Camera Basics and Light Propagation , p.35-38; 1- Camera Basics and Light Propagation , p.30-34; 1- Camera Basics and Light Propagation , p.70-74

**4. [Pinhole Camera Model & Optics / analyze]** When using a lens to approximate a pinhole camera model, what is the primary consequence of allowing light rays to pass further away from the center of the lens?
   A. The image becomes sharper but requires longer exposure times.
   B. The error in the approximation of the pinhole model increases. (correct)
   C. The intensity of the light reaching the sensor decreases due to fewer photons.
   D. The mapping between the object and the image plane becomes non-linear.
   _Why:_ According to the provided text, a lens is an approximation of the pinhole camera model where the corresponding points on the object, the image, and the center of the lens should lie on one line. The error in this approximation increases the further away a beam passes from the center of the lens (1- Camera Basics and Light Propagation , p.39). A larger aperture/hole is known to cause blurry images rather than increasing error directly through intensity changes (1- Camera Basics and Light Propagation , p.37), and while intensity depends on the number of photons, the specific consequence of rays passing far from the center mentioned in the text is the increase in approximation error (1- Camera Basics and Light Propagation , p.39).  _Evidence:_ 1- Camera Basics and Light Propagation , p.39-42

**5. [Light Propagation Models / remember]** Which of the following is one of the three models used in physics to describe light propagation?
   A. Wave optics based on Maxwell’s equations (correct)
   B. Refraction-only optics based on Snell's law
   C. Shadow-based optics based on occlusion
   D. Intensity-based optics based on photon counting
   _Why:_ The three models used in physics to describe light propagation are geometric (or ray) optics, wave optics based on Maxwell’s equations, and particle/quantum optics based on the wave–particle duality (1- Camera Basics and Light Propagation , p.27). Therefore, wave optics based on Maxwell's equations is a correct description of one of these models.  _Evidence:_ 1- Camera Basics and Light Propagation , p.27-29

**6. [Homogeneous Coordinates Conversion / apply]** A point is represented in 4D homogeneous coordinates by the vector $[8, -4, 12, 4]^T$. What are its corresponding 3D Euclidean coordinates?
   A. [2, -1, 3] (correct)
   B. [8, -4, 12]
   C. [0.5, -0.25, 1.5]
   D. [2, -1]
   _Why:_ To convert from homogeneous coordinates $[U, V, W, T]^T$ to Euclidean coordinates, one must first normalize the vector by dividing the first three components by the fourth component ($T$), resulting in $[U/T, V/T, W/T, 1]^T$, and then take the first three components as the Euclidean vector $[U/T, V/T, W/T]^T$ (2- Homogeneous Coordinates, p.20). Given the vector $[8, -4, 12, 4]^T$, we divide each component by $T=4$: $8/4 = 2$, $-4/4 = -1$, and $12/4 = 3$. Thus, the Euclidean coordinates are $[2, -1, 3]^T$. The option [8, -4, 12] is incorrect because it fails to perform the division by $T$; the option [0.5, -0.25, 1.5] is incorrect because it results from dividing by $16$ instead of $4$; and the option [2, -1] represents a 2D Euclidean vector, whereas the input was a 4D homogeneous vector representing a 3D point.  _Evidence:_ 2- Homogeneous Coordinates, p.19-20

**7. [Projective Geometry & Vanishing Points / understand]** In the context of perspective projection and vanishing points, which of the following best describes the relationship between parallel lines?
   A. Parallel lines always maintain their constant distance from one another in the projection.
   B. All lines that are parallel in 3D space will intersect at a single vanishing point. (correct)
   C. The projection process preserves the parallelism of all lines in the image.
   D. Parallel lines are mapped to lines that never meet, even when using homogeneous coordinates.
   _Why:_ In perspective projection, parallel lines may not remain parallel and instead appear to converge at a specific location known as a vanishing point (2- Homogeneous Coordinates, p.7). This vanishing point represents the 'point at infinity' for those parallel lines (2- Homogeneous Coordinates, p.9), meaning all mapped parallel lines intersect at this single point (2- Homogeneous Coordinates, p.58).  _Evidence:_ 2- Homogeneous Coordinates, p.6-8; 2- Homogeneous Coordinates, p.9-13; 2- Homogeneous Coordinates, p.58-60

**8. [Projective Geometry & Vanishing Points / analyze]** In the context of a pinhole camera projection, which of the following best describes how the relationship between lines and angles changes when moving from Euclidean space to its perspective projection?
   A. Straight lines are transformed into curves, while parallel lines remain parallel.
   B. The lengths of all objects are preserved, but the angles between intersecting lines change.
   C. Lines remain straight, but their parallelism is not necessarily preserved and angles between them may change. (correct)
   D. Parallel lines always intersect at a finite point within the Euclidean plane.
   _Why:_ A pinhole camera is line-preserving, meaning straight lines stay straight (2- Homogeneous Coordinates, p.6; 2- Homogeneous Coordinates, p.7). However, it is not length-preserving and not angle-preserving, meaning the angles between lines change (2- Homogeneous Coordinates, p.6). Furthermore, in perspective projection, parallel lines may not remain parallel as they are mapped to intersect at a vanishing point (2- Homogeneous Coordinates, p.7; 2- Homogeneous Coordinates, p.8).  _Evidence:_ 2- Homogeneous Coordinates, p.6-8; 2- Homogeneous Coordinates, p.23-28

**9. [2D/3D Transformations & Matrices / apply]** A transformation is applied to a set of points in 3D space that preserves parallel lines but does not preserve angles. Given this constraint, what is the maximum number of parameters required to fully describe this specific type of transformation?
   A. 6 parameters
   B. 7 parameters
   C. 12 parameters (correct)
   D. 15 parameters
   _Why:_ The description 'preserves parallel lines but does not preserve angles' refers to an affine transformation (2- Homogeneous Coordinates, p.30). According to the provided information, an affine transformation in 3D requires 12 parameters, consisting of 3 translations, 3 rotations, 3 scales, and 3 shears (2- Homogeneous Coordinates, p.30). The other options are incorrect because: 6 parameters describe a rigid body transformation (2- Homogeneous Coordinates, p.29); 7 parameters describe a similarity transformation (2- Homogeneous Coordinates, p.30); and 15 parameters describe a general projective transformation (2- Homogeneous Coordinates, p.31).  _Evidence:_ 2- Homogeneous Coordinates, p.29-32

**10. [2D/3D Transformations & Matrices / analyze]** A transformation is applied to a 3D object that maintains the parallelism of all lines but does not preserve angles between them. Based on the relationship between transformation types, which of the following best describes the properties and parameter count of this transformation?
   A. It is an affine transformation characterized by 12 parameters. (correct)
   B. It is a similarity transformation characterized by 7 parameters.
   C. It is a projective transformation characterized by 15 parameters.
   D. It is a rigid body transformation characterized by 6 parameters.
   _Why:_ The description 'maintains the parallelism of all lines but does not preserve angles' identifies an affine transformation (2- Homogeneous Coordinates, p.30). According to the provided information, an affine transformation is defined by 12 parameters (2- Homogeneous Coordinates, p.30). A similarity transformation preserves angles (2- Homogeneous Coordinates, p.30), a projective transformation allows parallel lines to become non-parallel (2- Homogeneous Coordinates, p.31), and a rigid body transformation is a more constrained subset of transformations (2- Homogeneous Coordinates, p.29/p.33).  _Evidence:_ 2- Homogeneous Coordinates, p.29-32; 2- Homogeneous Coordinates, p.33-35

**11. [Line Equations & Intersections / apply]** Given a point $\mathbf{x} = [x, y, 1]^T$ and a line $\mathbf{l} = [l_1, l_2, l_3]^T$, which mathematical condition must be satisfied to determine if the point lies on the line?
   A. The dot product $\mathbf{x} \cdot \mathbf{l}$ must equal zero. (correct)
   B. The determinant of the matrix formed by $\mathbf{x}$ and $\mathbf{l}$ must equal one.
   C. The cross product of $\mathbf{x}$ and $\mathbf{l}$ must be a null vector.
   D. The sum of the components $x_i l_i$ must equal one.
   _Why:_ A point $\mathbf{x}$ lies on a line $\mathbf{l}$ if and only if their dot product equals zero ($\mathbf{x} \cdot \mathbf{l} = 0$) (2- Homogeneous Coordinates, p.42).  _Evidence:_ 2- Homogeneous Coordinates, p.40-43

**12. [Points and Lines at Infinity / understand]** In the context of projective geometry and homogeneous coordinates, what can be understood about parallel lines?
   A. All parallel lines intersect at a single vanishing point. (correct)
   B. Parallel lines are represented as having different points at infinity based on their distance.
   C. Every direction in 3D space is associated with multiple potential vanishing points.
   D. Parallel lines do not have an intersection point even when using homogeneous coordinates.
   _Why:_ In projective geometry, all parallel lines meet at one point at infinity, which is also referred to as a vanishing point (2- Homogeneous Coordinates, p.57; 2- Homogeneous Coordinates, p.58; 2- Homogeneous Coordinates, p.9). The other options are incorrect because every direction has exactly one vanishing point (2- Homogeneous Coordinates, p.9) and the purpose of homogeneous coordinates is to explicitly model these infinitely distant points with finite coordinates (2- Homogeneous Coordinates, p.55).  _Evidence:_ 2- Homogeneous Coordinates, p.53-57; 2- Homogeneous Coordinates, p.58-60; 2- Homogeneous Coordinates, p.9-13

**13. [Camera Extrinsics & Intrinsics / remember]** In the context of camera parameters, what does the center of projection (the origin of the camera coordinate system) represent?
   A. The translation between the world and camera coordinate systems
   B. The rotation from the world to the camera coordinate system
   C. An extrinsic parameter also known as the camera center (correct)
   D. A component of the intrinsic parameters
   _Why:_ The center of projection, which is the origin of the camera coordinate system, is an extrinsic parameter often referred to as the camera center (3- Camera Parameters Extrinsics and Intrinsic, p.14). The translation and rotation are also extrinsic parameters used to describe the transformation between world and camera systems, but they are distinct from the center itself (3- Camera Parameters Extrinsics and Intrinsic, p.15). Intrinsic parameters refer to the process of projecting points from the camera coordinate system to the sensor (3- Camera Parameters Extrinsics and Intrinsic, p.18).  _Evidence:_ 3- Camera Parameters Extrinsics and Intrinsic, p.14-18

**14. [Camera Extrinsics & Intrinsics / apply]** A researcher is attempting to reconstruct a 3D point from a single 2D image point using the known projection matrix $P$. During the inversion of this projective mapping, what specific limitation is encountered regarding the reconstruction of the 3D point?
   A. The transformation between the image plane and the sensor is not invertible due to model deviations.
   B. The central projection intrinsics are not invertible, meaning we cannot reconstruct the 3D point itself but only the ray passing through it. (correct)
   C. The rotation matrix components $\omega$, $\phi$, and $\kappa$ cannot be determined from a single point.
   D. The translation vector $X_0$ is lost during the projective mapping.
   _Why:_ When inverting the projective mapping, we cannot reconstruct the original 3D point itself; instead, we can only determine the ray passing through that 3D point from the camera origin (3- Camera Parameters Extrinsics and Intrinsic, p.60). This limitation exists because central projection intrinsics are not invertible (3- Camera Parameters Extrinsics and Intrinsic, p.18). While transformations from the image plane to the sensor are considered invertible, model deviations can affect this process (3- Camera Parameters Extrinsics and Intrinsic, p.18).  _Evidence:_ 3- Camera Parameters Extrinsics and Intrinsic, p.58-62; 3- Camera Parameters Extrinsics and Intrinsic, p.63-66

**15. [Camera Calibration & Projection Mapping / analyze]** In the context of the three-step mapping process used to model camera projection, which of the following best describes the relationship between the first step and the subsequent steps?
   A. The first step defines an ideal perspective projection where all rays are straight lines passing through a single projection center, while later steps account for deviations from this idealization. (correct)
   B. The first step involves mapping coordinates to the sensor pixel grid, whereas the second step compensates for lens distortion.
   C. The first step requires the application of extrinsic rotation and translation matrices, while the subsequent steps handle only intrinsic parameters.
   D. The first step is an affine transformation that incorporates scale and shear, while the following steps focus on the rigid body motion of the camera.
   _Why:_ The mapping process is divided into three steps: 1) Ideal perspective projection to the image plane, 2) Mapping to the sensor coordinate system (pixels), and 3) Compensation for the fact that the first two mappings are idealized (e.g., non-linear errors). The ideal projection assumes a distortion-free lens where all rays pass through the projection center (the camera origin) (3- Camera Parameters Extrinsics and Intrinsic, p.19, p.21). The subsequent steps involve mapping to the sensor and compensating for errors like scale difference, shear, or non-linear distortions (3- Camera Parameters Extrinics and Intrinsic, p.34, p.36, p.44).  _Evidence:_ 3- Camera Parameters Extrinsics and Intrinsic, p.19-25

**16. [Camera Calibration & Projection Mapping / analyze]** In the context of a camera mapping process, if we consider the step involving the transformation to the sensor coordinate system, which of the following best describes how linear errors are addressed?
   A. By applying an affine transformation that compensates for scale differences in x and y, shear, and the principal point location (correct)
   B. By implementing non-linear compensation for lens distortion and ray deviation from the projection center
   C. By using a rigid body transformation to align the camera origin with the world coordinate system
   D. By adjusting the distance between the center of projection and the image plane
   _Why:_ The mapping to the sensor coordinate system involves addressing linear errors. According to the documentation, this step includes compensating for the location of the principal point, scale differences in x and y, and shear (3- Camera Parameters Extrinsics and Intrinsic, p.36), which is achieved through an affine transformation containing 5 parameters: camera constant, principal point, scale difference, and shear (3- Camera Parameters Extrinsics and Intrinsic, p.40). Non-linear errors, such as lens distortion, are a separate subsequent step in the mapping process (3- Camera Parameters Extrinsics and Intrinsic, p.19, p.44). The rigid body transformation relates to extrinsics rather than the sensor coordinate mapping (3- Camera Parameters Extrinsics and Intrinsic, p.20), and the camera constant is a specific parameter within the intrinsic/sensor mapping rather than the method for addressing all linear errors.  _Evidence:_ 3- Camera Parameters Extrinsics and Intrinsic, p.19-25; 3- Camera Parameters Extrinsics and Intrinsic, p.38-44

**17. [Robotic Kinematics & DH Parameters / understand]** In the Denavit-Hartenberg parameterization, which parameter is considered a joint parameter that varies when dealing with a prismatic joint?
   A. the link twist ($\alpha_i$)
   B. the link offset ($d_i$) (correct)
   C. the link length ($a_i$)
   D. the joint angle ($\theta_i$)
   _Why:_ In DH parameterization, parameters are divided into link parameters (length and twist) and joint parameters (offset and angle). For a prismatic joint, the variable parameter is the link offset ($d_i$), whereas for a revolute joint, the variable parameter is the joint angle ($\theta_i$).  _Evidence:_ Lecture-Slides (1), p.142-143

**18. [Robotic Kinematics & DH Parameters / apply]** In a robotic manipulator where the fourth joint is prismatic and its motion consists of translation along the $x_2$ axis, which DH parameter must be treated as the variable to represent this joint's motion?
   A. $\theta_4$
   B. $d_4$ (correct)
   C. $a_4$
   D. $\text{the link twist } \alpha_4$
   _Why:_ For a prismatic joint, the parameter that varies is the link offset $d_i$ (Lecture-Slides (1), p.143). In the provided Example 3, the fourth joint ($q_4$) is identified as a prismatic joint with translation along the $x_2$ axis (Lecture-Slides (1), p.169), and its corresponding DH parameter table shows that $d_4 = q_4$, where $q_4$ is the variable (Lecture-Slides (1), p.170). The other parameters like $\theta_i$ are variables for revolute joints, while $a_i$ and $\alpha_i$ are link parameters.  _Evidence:_ Lecture-Slides (1), p.142-143; Lecture-Slides (1), p.168-169; Lecture-Slides (1), p.170-171

**19. [Homogeneous Transformations in Robotics / apply]** A robotic system uses a sequence of coordinate frames where frame {A} is transformed to frame {B} by $^A_BT$, and frame {B} is subsequently transformed to frame {C} by $^B_CT$. What is the correct expression for the single transformation matrix that maps frame {C} directly to frame {A}?
   A. $^A_CT = ^B_CT \text{ } ^A_BT$
   B. $^A_CT = ^A_BT \text{ } ^B_CT$ (correct)
   C. $^A_CT = ^A_BT^{-1} \text{ } ^B_CT^{-1}$
   D. $^A_CT = ^B_CT^{-1} \text{ } ^A_BT$
   _Why:_ When composing transformations between successive coordinate frames, the transformation from frame A to C is found by multiplying the transformation from A to B by the transformation from B to C ($^A_CT = ^A_BT \text{ } ^B_CT$), as shown in the transform equation diagrams (Lecture-Slides (1)).  _Evidence:_ Lecture-Slides (1), p.136-138

**20. [Homogeneous Transformations in Robotics / analyze]** Given a robotic arm where the transformation from frame 0 to frame 1 is represented by ${}^0T_1$ and the transformation from frame 1 to frame 2 is represented by ${}^1T_2$, which operation correctly determines the transformation from frame 0 to frame 2?
   A. The sum of the matrices: ${}^0T_1 + {}^1T_2$
   B. The product of the matrices in order: ${}^0T_1 \times {}^1T_2$ (correct)
   C. The inverse of the product: $({}^0T_1 \times {}^1T_2)^{-1}$
   D. The difference of the matrices: ${}^0T_1 - {}^1T_2$
   _Why:_ To find the transformation from a base frame to a subsequent frame in a chain (forward kinematics), you must compose the individual transformations. As demonstrated in the examples for multiple links, the composition of transformations follows the matrix multiplication rule: ${}^0T_2 = {}^0T_1 \times {}^1T_2$ (Lecture-Slides (1), p.137; Lecture-Slides (1)). Summing or subtracting matrices does not represent the composition of coordinate frame transformations.  _Evidence:_ Lecture-Slides (1), p.136-138

**21. [Jacobian Matrices & Vector Representation / apply]** Suppose you are given a representation $x$ composed of two components, $x_P$ and $x_R$, such that $x = [x_P^T, x_R^T]^T$. If the derivative of this representation is related to the generalized velocities $\dot{q}$ by a Jacobian matrix $J_x(q)$ that can be decomposed into an error/transformation matrix $E(x)$ and a base Jacobian $J_0(q)$, how should $J_x(q)$ be calculated?
   A. By calculating the product of the transformation matrix $E(x)$ and the base Jacobian $J_0(q)$ (correct)
   B. By summing the error matrix $E(x)$ and the base Jacobian $J_0(q)$
   C. By dividing the transformation matrix $E(x)$ by the base Jacobian $J_0(q)$
   D. By finding the partial derivatives of $E(x)$ with respect to $J_0(q)$
   _Why:_ The Jacobian $J_x(q)$ for a given representation can be expressed as the product of an error/transformation matrix $E(x)$ and a base Jacobian $J_0(q)$, following the formula $J_x(q) = E(x) J_0(q)$ (Lecture-Slides (1), p.202 and p.208).  _Evidence:_ Lecture-Slides (1), p.201-202; Lecture-Slides (1), p.208-209

**22. [Robot Motion Control & Architecture / understand]** In the functional architecture of an autonomous mobile robot, which module is responsible for receiving a path and translating it into physical action within the real world environment?
   A. Cognition
   B. Motion Control (correct)
   C. Localization
   D. Perception
   _Why:_ The Motion Control module receives a Path from the Cognition module and sends an arrow back to the Real World Environment, representing physical action/movement (Lecture-Slides (1), p.461; Lecture-Slides (1), p.579). Perception provides input from the environment to Localization (Lecture-Slides (1), p.461), Localization provides position and global maps to Cognition (Lecture-Slides (1), p.579), and Cognition produces the path used by Motion Control (Lecture-Slides (1), p.461).  _Evidence:_ Lecture-Slides (1), p.461-462; Lecture-Slides (1), p.579-580

**23. [Robot Motion Control & Architecture / apply]** A designer is developing a functional architecture for an autonomous wheeled robot and needs to establish how information flows between modules. If the Localization module has successfully determined the robot's position and generated a global map, which module should receive this specific data next to facilitate high-level decision making?
   A. Motion Control
   B. Cognition (correct)
   C. Perception
   D. Real World Environment
   _Why:_ According to the functional architecture for autonomous mobile robots, the Localization module outputs 'Position' and a 'Global Map' directly to the Cognition module (Lecture-Slides (1), p.461; Lecture-Slides (1), p.579; Lecture-Slides (1), p.483). The Motion Control module receives a 'Path' from Cognition, not directly from Localization (Lecture-Slides (1), p.461). Perception provides data to Localization, and the Real World Environment is the physical context that interacts with Perception and Motion Control, but does not receive the global map from Localization.  _Evidence:_ Lecture-Slides (1), p.461-462; Lecture-Slides (1), p.579-580; Lecture-Slides (1), p.483-484

**24. [Laser Range Sensors & TOF / remember]** Which of the following best describes the relationship between signal amplitude and measurement quality in a laser range sensor?
   A. The uncertainty of the range estimate is inversely proportional to the square of the received signal amplitude. (correct)
   B. The uncertainty of the range estimate increases as the square of the received signal amplitude.
   C. The uncertainty of the range estimate is directly proportional to the received signal amplitude.
   D. The uncertainty of the range estimate remains constant regardless of the signal amplitude.
   _Why:_ The uncertainty of the range estimate (the phase/time estimate) is inversely proportional to the square of the received signal amplitude. This means that darker or more distant objects, which produce weaker signals, result in poorer range estimates compared to closer, brighter objects (Lecture-Slides (1), p.545).  _Evidence:_ Lecture-Slides (1), p.542-545

**25. [Map Representation & Topological Decomposition / understand]** In a topological decomposition of an environment, what do the nodes and edges specifically represent?
   A. nodes represent distances and edges represent connectivity
   B. nodes represent locations and edges represent connectivity (correct)
   C. nodes represent obstacles and edges represent traversable paths
   D. nodes represent connectivity and edges represent locations
   _Why:_ In topological decomposition, nodes are used to represent specific locations, while edges represent the connectivity between those locations (Lecture-Slides (1), p.694). The other options incorrectly swap these roles or assign different meanings like distances or obstacles.  _Evidence:_ Lecture-Slides (1), p.694-697

**26. [Feature Extraction & Object Recognition / understand]** In the context of hierarchical feature extraction for object recognition, how is the relationship between low-level image patches and higher-level features structured?
   A. Low-level patches are aggregated into higher-level feature nodes through a tree structure (correct)
   B. Each high-dimensional descriptor in the descriptors space maps directly to a single leaf node
   C. The process involves mapping local image features to numerical descriptors via a red path from the root
   D. Higher-level features are used to discard spatial relationships between individual image patches
   _Why:_ In the hierarchical feature extraction process depicted for object recognition, the system uses a tree structure where lower-level patches (leaf nodes) are connected to higher-level feature nodes (such as green hexagons or pentagons) via black lines representing hierarchical aggregation (Lecture-Slides (1), p.610; Lecture-Slides (1), p.611). The other options are incorrect because: descriptors space involves mapping keypoints to dots, not mapping to leaf nodes (Lecture-Slides (1), p.590); the red path represents the matching process from features back to the root, not the definition of the mapping itself (Lecture-Slides (1), p.610); and while the visual vocabulary does discard spatial relationships, this is a limitation of the technique rather than how the feature extraction hierarchy itself is structured (Lecture-Slides (1), p.612).  _Evidence:_ Lecture-Slides (1), p.610-611

**27. [Feature Extraction & Object Recognition / apply]** A robot is performing scene recognition using a 'Bag of Words' approach and encounters two different images containing the exact same set of visual features, but arranged in completely different spatial layouts. According to the principles of this technique, how will the system evaluate the similarity between these two images?
   A. The system will identify them as a 100% match because the visual vocabulary discards spatial relationships. (correct)
   B. The system will reject the match because it requires geometric verification via RANSAC to confirm feature consistency.
   C. The system will detect a mismatch because the different arrangement of features changes the resulting image histogram divergence.
   D. The system will only recognize the match if the features are mapped to the same intermediate blue nodes in the hierarchy tree.
   _Why:_ The 'Bag of Words' approach uses a visual vocabulary that holds appearance information but discards the spatial relationships between features. Consequently, two images with the same features, even if shuffled or rearranged, will result in a 100% match (Lecture-Slides (1), p.612). Geometric verification (like RANSAC) is an additional step used only when different arrangements of the same features are expected and must be checked for consistency.  _Evidence:_ Lecture-Slides (1), p.612-615

**28. [Camera Models and Light Propagation / understand]** When considering the lens as an approximation of a pinhole camera model, which of the following statements accurately describes the relationship between light rays and the center of the lens?
   A. The further a beam passes from the center of the lens, the greater the error in the approximation. (correct)
   B. All rays passing through the lens are assumed to intersect at a single point regardless of their distance from the center.
   C. The error in the lens approximation decreases as the beams pass further away from the center of the lens.
   D. The use of an aperture increases the error by allowing more light beams to pass through the lens.
   _Why:_ In the lens approximation of a pinhole camera, the corresponding point on the object, the image, and the center of the lens should lie on one line. The error in this approximation increases as the beam passes further away from the center of the lens (1- Camera Basics and Light Propagation , p.39). Using an aperture is actually a method used to limit this error by restricting the light that passes through (1- Camera Basics and Light Propagation , p.39).  _Evidence:_ 1- Camera Basics and Light Propagation , p.39-42

**29. [Camera Parameters: Extrinsics and Intrinsics / analyze]** When attempting to reconstruct a 3D point from its projected image coordinates using the inverse mapping, why is it impossible to directly recover the exact position of the original 3D point?
   A. The central projection process is not an invertible transformation. (correct)
   B. The intrinsic parameters describing model deviations are non-invertible.
   C. The extrinsic parameters representing rotation and translation cannot be reversed.
   D. The transformation from the image plane to the sensor is non-invertible.
   _Why:_ The central projection (the mapping from the camera coordinate system to the sensor) is explicitly identified as a non-invertible transformation (3- Camera Parameters Extrinsics and Intrinsic, p.18). Because of this lack of invertibility, while we can reconstruct the ray passing through the 3D point, we cannot reconstruct the specific 3D point itself (3- Camera Parameters Extrinsics and Intrinsic, p.60). The other options are incorrect because transformations from the image plane to the sensor and model deviations are described as invertible (3- Camera Parameters Extrinsic and Intrinsic, p.18), and extrinsic parameters involve rotation and translation which can be mathematically reversed.  _Evidence:_ 3- Camera Parameters Extrinsics and Intrinsic, p.8-11; 3- Camera Parameters Extrinsics and Intrinsic, p.14-18
