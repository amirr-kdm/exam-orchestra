# exam_multi

**1. [Camera Sensor & Light Properties / remember]** Which of the following best describes the relationship between light intensity and photons as captured by a camera sensor?
   A. Intensity is inversely proportional to the number of photons reaching the pixel.
   B. Intensity is proportional to the number of photons reaching the pixel. (correct)
   C. Intensity depends only on the wavelength of the incoming photons.
   D. Intensity is determined by the size of the sensor chip rather than photon count.
   _Why:_ The intensity of light is directly proportional to the number of photons that reach the camera's sensor pixels (1- Camera Basics and Light Propagation , p.71). Each pixel acts as a photon counter, where larger values indicate more photons have been collected.  _Evidence:_ 1- Camera Basics and Light Propagation , p.70-74

**2. [Image Formation & Artifacts / understand]** When performing demosaicing to obtain RGB values for all pixels in an image, where are errors most likely to manifest?
   A. In areas with uniform color and texture
   B. Around edges within the image (correct)
   C. Only at the center of the sensor
   D. Within the aperture opening
   _Why:_ Demosaicing is the process of interpolating missing color values to obtain RGB values for all pixels. However, this interpolation process leads to errors, which typically occur around edges (1- Camera Basics and Light Propagation , p.16).  _Evidence:_ 1- Camera Basics and Light Propagation , p.15-17

**3. [Image Formation & Artifacts / apply]** You are processing a raw image from a sensor where color values were missing for certain pixels and you apply an interpolation method to estimate them. If you observe noticeable color artifacts or blurring specifically around high-contrast edges in your resulting image, what is the most likely cause?
   A. The light propagation through different materials caused refraction errors
   B. Errors resulting from the demosaicing process (correct)
   C. A lack of sufficient aperture size in a pinhole model
   D. Misalignment between the camera and the world coordinate system
   _Why:_ Demosaicing is the process of interpolating missing color values to obtain RGB values for all pixels (1- Camera Basics and Light Propagation , p.15). However, this interpolation process inherently leads to errors, which typically occur around edges in the image (1- Camera Basics and Light Propagation , p.16).  _Evidence:_ 1- Camera Basics and Light Propagation , p.15-17

**4. [Pinhole Camera Model & Optics / remember]** Which of the following is one of the three fundamental assumptions made in the pinhole camera and thin lens models?
   A. All image points lie on a single plane (correct)
   B. The aperture size must remain constant to avoid blur
   C. Light travels at different speeds through all materials
   D. Every ray from an object point must pass through the lens center
   _Why:_ According to the pinhole camera model assumptions, one of the three key assumptions is that all image points lie on a plane (1- Camera Basics and Light Propagation , p.41). The other options are incorrect because: while light travels at different speeds in different materials (1- Camera Basics and Light Propagation , p.30), it does not mean it travels at different speeds through 'all' materials in a way that constitutes an assumption of the model; the model assumes rays from an object point to an image point are straight lines (1- Camera Basics and Light Propagation , p.41); and while a lens approximates a pinhole where rays pass through the center, the specific assumption listed is that all rays from an object point intersect in a single point or lie on a plane, rather than requiring every ray to pass through the lens center (1- Camera Basics and Light Propagation , p.41).  _Evidence:_ 1- Camera Basics and Light Propagation , p.39-42

**5. [Pinhole Camera Model & Optics / analyze]** When using a lens to approximate a pinhole camera model, what is the primary consequence of allowing light rays to pass further away from the center of the lens?
   A. The image will become sharper due to increased photon count.
   B. The error in the approximation of the pinhole model increases. (correct)
   C. The relationship between the object and image points becomes non-linear.
   D. The exposure time required for a clear image decreases.
   _Why:_ According to the principles of lens approximation, while a lens serves as an approximation of a pinhole, the further away a beam passes from the center of the lens, the larger the error in this approximation becomes (1- Camera Basics and Light Propagation , p.39). Increasing the distance from the center does not necessarily increase sharpness (it actually increases error), and while aperture size affects exposure time and light, it does not change the fundamental linear mapping of the pinhole model (1- Camera Basics and Light Propagation , p.36; 1- Camera Basics and Light Propagation , p.39).  _Evidence:_ 1- Camera Basics and Light Propagation , p.39-42

**6. [Light Propagation Models / remember]** Which of the following is one of the three models used in physics to describe light propagation?
   A. Wave optics based on Maxwell’s equations (correct)
   B. Ray-wave duality model
   C. Refractive index modeling
   D. Pinhole approximation model
   _Why:_ According to the provided text, there are three specific models for describing light propagation in physics: geometric or ray optics, wave optics based on Maxwell's equations, and particle/quantum optics based on the wave-particle duality (1- Camera Basics and Light Propagation , p.27). The other options are not listed as the fundamental physical models for light propagation.  _Evidence:_ 1- Camera Basics and Light Propagation , p.27-29

**7. [Homogeneous Coordinates Conversion / apply]** A point in 3D space is represented by the homogeneous coordinate vector $\mathbf{X} = [4, 8, 12, 2]^T$. What are the corresponding Euclidean coordinates for this point?
   A. [4, 8, 12]
   B. [2, 4, 6] (correct)
   C. [0.5, 1, 1.5]
   D. [8, 16, 24]
   _Why:_ To convert from a homogeneous coordinate vector to its Euclidean representation, one must divide the first $n$ components by the $(n+1)$-th component (the scaling factor $T$) to create a normalized vector where the last component is $1$, then extract the resulting $n$-dimensional vector. For the vector $[4, 8, 12, 2]^T$, we divide each of the first three components by $T=2$: $4/2 = 2$, $8/2 = 4$, and $12/2 = 6$. This results in the Euclidean vector $[2, 4, 6]^T$ (2- Homogeneous Coordinates, p.20). The other options are incorrect because they either fail to perform the division, use an incorrect divisor, or incorrectly multiply the components.  _Evidence:_ 2- Homogeneous Coordinates, p.19-20

**8. [Projective Geometry & Vanishing Points / understand]** In the context of perspective projection through a pinhole camera, how are parallel lines treated?
   A. Parallel lines always remain parallel in the projected image.
   B. The angles between parallel lines are preserved during projection.
   C. All mapped parallel lines intersect at a vanishing point. (correct)
   D. Parallel lines are transformed into perpendicular lines.
   _Why:_ In perspective projection (such as with a pinhole camera), parallel lines may not remain parallel; instead, all mapped parallel lines intersect at a single point known as the vanishing point (2- Homogeneous Coordinates, p.7; 2- Homogeneous Coordinates, p.8; 2- Homogeneous Coordinates, p.9). The other options are incorrect because pinhole cameras are not angle-preserving (2- Homogeneous Coordinates, p.6) and parallel lines specifically lose their parallelism in the projection.  _Evidence:_ 2- Homogeneous Coordinates, p.6-8; 2- Homogeneous Coordinates, p.9-13; 2- Homogeneous Coordinates, p.23-28

**9. [Projective Geometry & Vanishing Points / apply]** When observing a set of railroad tracks receding into the distance through a pinhole camera, which of the following best describes why the parallel rails appear to converge at a single point on the horizon?
   A. The pinhole camera preserves angles between lines, forcing them to meet.
   B. The transformation is not length-preserving, causing the space between the rails to shrink.
   C. All mapped parallel lines intersect in a vanishing point that represents their point at infinity. (correct)
   D. The camera projection maintains the Euclidean property of parallelism for all distant objects.
   _Why:_ In a pinhole camera projection (perspective projection), straight lines are preserved but parallel lines do not remain parallel; instead, all mapped parallel lines intersect at a specific vanishing point, which is the 'point at infinity' for those lines (2- Homogeneous Coordinates, p.9; 2- Homogeneous Coordinates, p.7). The convergence of railroad tracks is a classic visual example of this phenomenon (2- Homogeneous Coordinates, p.8; 2- Homogeneous Coordinates, p.59). The other options are incorrect because: the camera is not angle-preserving (2- Homogeneous Coordinates, p.6), and it does not maintain Euclidean parallelism for all lines (2- Homogeneous Coordinates, p.7/p.9).  _Evidence:_ 2- Homogeneous Coordinates, p.9-13; 2- Homogeneous Coordinates, p.6-8; 2- Homogeneous Coordinates, p.23-28; 2- Homogeneous Coordinates, p.58-60

**10. [2D Transformations & Line Equations / apply]** A transformation is applied to a set of parallel lines such that they no longer remain parallel and instead intersect at a vanishing point. Which type of transformation is being described?
   A. Affine transformation
   B. Projective transformation (correct)
   C. Similarity transformation
   D. Rigid body transformation
   _Why:_ The description states that parallel lines are no longer parallel and intersect at a vanishing point. According to the provided text, a projective transformation has 3 parameters that are the reason why 'parallel lines may not stay parallel' (2- Homogeneous Coordinates, p.31), whereas an affine transformation is characterized by the property that 'parallel lines remain parallel' (2- Homogeneous Coordinates, p.30).  _Evidence:_ 2- Homogeneous Coordinates, p.29-32

**11. [2D Transformations & Line Equations / analyze]** When analyzing the properties of geometric transformations, which of the following best describes why a projective transformation is considered more complex than an affine transformation?
   A. It introduces three additional parameters that allow parallel lines to no longer remain parallel. (correct)
   B. It requires 12 parameters to account for translation, rotation, scale, and shear.
   C. It is an invertible linear mapping that cannot be represented using homogeneous coordinates.
   D. It preserves angles but lacks the ability to maintain the parallelism of lines.
   _Why:_ A projective transformation is more complex because it includes 3 additional parameters beyond those found in an affine transformation, and these specific parameters are the reason that parallel lines may not stay parallel (2- Homogeneous Coordinates, p.31). An affine transformation is characterized by 12 parameters including translation, rotation, scale, and shear, but preserves parallelism (2- Homogeneous Coordinates, p.30). While projective transformations are invertible linear mappings in homogeneous space (2- Homogeneous Coordinates, p.23), they do not preserve angles (unlike similarity or affine transformations) and specifically cause parallel lines to intersect at vanishing points (2- Homogeneous Coordinates, p.9; p.31).  _Evidence:_ 2- Homogeneous Coordinates, p.29-32; 2- Homogeneous Coordinates, p.9-13

**12. [Points and Lines at Infinity / understand]** In the context of projective geometry and homogeneous coordinates, which of the following best describes the relationship between parallel lines?
   A. Parallel lines remain non-intersecting in all coordinate systems.
   B. All lines that are parallel to each other meet at a single point at infinity. (correct)
   C. Every pair of parallel lines intersects at a unique vanishing point that depends on the camera's position.
   D. Parallel lines intersect at different points at infinity based on their specific direction.
   _Why:_ In projective geometry using homogeneous coordinates, all parallel lines meet at one point at infinity (2- Homogeneous Coordinates, p.57; 2- Homogeneous Coordinates, p.58). This concept is visually demonstrated by the way railroad tracks appear to converge at a single vanishing point on the horizon (2- Homogeneous Coordinates, p.59). While every direction has exactly one vanishing point (2- Homogeneous Coordinates, p.9), the fundamental property is that all lines within a parallel set share the same intersection point at infinity.  _Evidence:_ 2- Homogeneous Coordinates, p.53-57; 2- Homogeneous Coordinates, p.58-60; 2- Homogeneous Coordinates, p.9-13; 2- Homogeneous Coordinates, p.64-65

**13. [Camera Extrinsics & Intrinsics / remember]** In the context of camera parameters, how are extrinsic parameters defined?
   A. A rotation matrix $R$ and a scaling factor $c$
   B. The translation between the world and camera coordinate systems and a rotation matrix $R$ (correct)
   C. The coordinates of the principal point $(x_H, y_H)$ and distortion coefficients $q_i$
   D. The center of projection and the intrinsic transformation from camera to sensor
   _Why:_ Extrinsic parameters are defined by the translation between the origin of the world coordinate system and the camera coordinate system (often denoted as $X_0$) and a rotation matrix $R$ (comprising parameters $\omega, \phi, \kappa$) (3- Camera Parameters Extrinsics and Intrinsic, p.15; 3- Camera Parameters Extrinsics and Intrinsic, p.62). The other options are incorrect because scaling factors and principal points are intrinsic parameters (3- Camera Parameters Extrinsics and Intrinsic, p.62), and distortion coefficients are also part of the intrinsic parameters in a general camera model (3- Camera Parameters Extrinsics and Intrinsic, p.68).  _Evidence:_ 3- Camera Parameters Extrinsics and Intrinsic, p.67-68; 3- Camera Parameters Extrinsics and Intrinsic, p.58-62; 3- Camera Parameters Extrinsics and Intrinsic, p.14-18

**14. [Camera Extrinsics & Intrinsics / apply]** A researcher is working with a camera model that includes all extrinsic parameters ($X_0$ and $R$) and intrinsic parameters including the principal point ($c$), homogeneous coordinates ($x_H, y_H$), and scaling/skew factors ($m, s$), but specifically excludes distortion coefficients ($q_1, q_2, \dots$). Which camera classification does this setup correspond to?
   A. affine camera
   B. Euclidian camera (correct)
   C. ideal camera
   D. normalized camera
   _Why:_ A Euclidian camera is defined by including the extrinsic parameters $X_0$ and $R$, and the intrinsic parameters $c$, $x_H, y_H$, and $m, s$, while excluding distortion coefficients ($q_1, q_2, \dots$) (3- Camera Parameters Extrinsict and Intrinsic, p.68). An ideal camera also includes these same parameters ($X_0, R, c, x_H, y_H, m, s$), but the classification specifically excluding distortion is the Euclidian camera (3- Camera Parameters Extrinsict and Intrinsic, p.68). A normalized camera only includes $X_0$, $R$, and $c$ (3- Camera Parameters Extrinsict and Intrinsic, p.68), and an affine camera excludes both $c$ and $x_H, y_H$ (3- Camera Parameters Extrinsict and Intrinsic, p.68).  _Evidence:_ 3- Camera Parameters Extrinsics and Intrinsic, p.67-68

**15. [Camera Calibration & Mapping / understand]** In the context of camera calibration matrices, how does the number of parameters for an ideal camera model compare to that of a Euclidean camera model?
   A. The ideal camera model requires 7 parameters, while the Euclidean camera model requires 9 parameters. (correct)
   B. The ideal camera model requires 6 parameters, while the Euclidean camera model requires 7 parameters.
   C. The ideal camera model requires 9 parameters, while the Euclidean camera model requires 11 parameters.
   D. The ideal camera model requires 7 parameters, while the Euclidean camera model requires 11 parameters.
   _Why:_ According to the calibration matrices description, an ideal camera ($^k\text{K}$) has 7 parameters (6+1), whereas a Euclidean camera ($^p\text{K}$) has 9 parameters (6+3).  _Evidence:_ 3- Camera Parameters Extrinsics and Intrinsic, p.69-70

**16. [Camera Calibration & Mapping / apply]** A researcher is analyzing a camera model where the intrinsic parameters are fully known and remain constant over time. Which of the following terms best describes this specific camera setup?
   A. uncalibrated camera
   B. metric camera (correct)
   C. affine camera
   D. Euclidian camera
   _Why:_ A camera is called a metric camera if its intrinsic parameters are known and do not change (3- Camera Parameters Extrinsics and Intrinsic, p.70). An uncalibrated camera refers to a setup where intrinsics are unknown (3- Camera Parameters Extrinsics and Intrinsic, p.70). Affine and Euclidian refer to specific types of calibration matrices with different parameter counts and structures, rather than the state of knowing the parameters (3- Camera Parameters Extrinsics and Intrinsic, p.69).  _Evidence:_ 3- Camera Parameters Extrinsics and Intrinsic, p.69-70

**17. [Robotic Kinematics & DH Parameters / apply]** In a robotic manipulator where the fourth joint is defined as a prismatic joint with translation along the $x_2$ axis, which Denavit-Hartenberg parameter will be variable?
   A. the link length $a_i$
   B. the link twist $\alpha_i$
   C. the link offset $d_i$ (correct)
   D. the joint angle $\theta_i$
   _Why:_ For a prismatic joint, the parameter that varies is the link offset $d_i$. This is because a prismatic joint involves linear translation rather than rotation. In the specific example provided (Example 3), the fourth joint is described as a prismatic joint with translation along the $x_2$ axis, and in general DH parameterization, $d_i$ is the variable parameter for prismatic joints (Lecture-Slides (1), p.143). The other parameters like link length ($a_i$), link twist ($\alpha_i$), or joint angle ($\theta_i$) are either fixed for that joint type or represent different physical properties.  _Evidence:_ Lecture-Slides (1), p.142-143

**18. [Homogeneous Transformations in Robotics / apply]** Given a sequence of coordinate frame transformations where frame $A$ is transformed to frame $B$ by ${}^A_BT$ and frame $B$ is transformed to frame $C$ by ${}^B_CT$, which mathematical expression correctly represents the transformation from frame $C$ expressed in frame $A$?
   A. ${}^A_CT = {}^B_CT \text{ } {}^A_BT$
   B. ${}^A_CT = {}^A_BT \text{ } {}^B_CT$ (correct)
   C. ${}^A_CT = ({}^A_BT)^{-1} \text{ } {}^B_CT$
   D. ${}^A_CT = {}^A_BT + {}^B_CT
   _Why:_ The composition of homogeneous transformations allows us to find the transformation from a base frame to a final frame by multiplying the intermediate transformation matrices in sequence. According to the transform equation principle, if we have a transformation from $A$ to $B$ and $B$ to $C$, the resulting transformation from $A$ to $C$ is the product of the two: ${}^A_CT = {}^A_BT \text{ } {}^B_CT$ (Lecture-Slides (1)).  _Evidence:_ Lecture-Slides (1), p.136-138

**19. [Jacobian Matrices & Differential Motion / apply]** Using the direct differentiation method for a vector-valued function $\mathbf{x} = f(\mathbf{q})$, how is the differential component $\delta x_i$ of the output vector expressed in terms of the joint variations $\delta q_j$?
   A. $\delta x_i = \frac{\partial f_i}{\partial q_i}\delta q_i$
   B. $\delta x_i = \sum_{j=1}^{n} \frac{\partial f_i}{\partial q_j} \delta q_j$ (correct)
   C. $\delta x_i = \prod_{j=1}^{n} \frac{\partial f_i}{\partial q_j} \delta q_j$
   D. $\delta x_i = \frac{\partial f_i}{\partial q_n} \delta q_1 + \dots + \frac{\partial f_i}{\partial q_1} \delta q_n$
   _Why:_ The Jacobian matrix is derived through direct differentiation where each differential component $\delta x_i$ of the vector $\mathbf{x}$ is calculated as the sum of the partial derivatives of that component with respect to each generalized coordinate $q_j$, multiplied by the corresponding variation $\delta q_j$. This is mathematically represented as $\delta x_i = \frac{\partial f_i}{\partial q_1}\delta q_1 + \dots + \frac{\partial f_i}{\partial q_n}\delta q_n$, which corresponds to the matrix form $\delta\mathbf{x} = J(q) \delta\mathbf{q}$ (Lecture-Slides (1), p.189). The other options are incorrect because: the first only considers a single joint; the third uses a product instead of a sum; and the fourth incorrectly reverses the indices of the partial derivatives and variations.  _Evidence:_ Lecture-Slides (1), p.185-189

**20. [Jacobian Matrices & Differential Motion / analyze]** When analyzing the relationship between the velocity of a representation $\dot{\mathbf{x}}$ and the joint velocities $\dot{\mathbf{q}}$, how can the Jacobian matrix $J_{\mathbf{x}}(q)$ be decomposed if the system is expressed via an error or transformation matrix $E(\mathbf{x})$ applied to a base Jacobian $J_0(q)$?
   A. The Jacobian is the sum of the transformation matrix and the base Jacobian.
   B. The Jacobian is the product of the transformation matrix $E(\mathbf{x})$ and the base Jacobian $J_0(q)$. (correct)
   C. The Jacobian is the inverse of the product between $E(\mathbf{x})$ and $J_0(q)$.
   D. The Jacobian is a scalar value derived from the determinant of $E(\mathbf{x})$.
   _Why:_ According to the definition for the Jacobian of a representation $\mathbf{x}$, the matrix $J_{\mathbf{x}}(q)$ can be expressed as the product of an error/transformation matrix $E(\mathbf{x})$ and a base Jacobian $J_0(q)$, specifically $J_{\mathbf{x}}(q) = E(\mathbf{x}) J_0(q)$ (Lecture-Slides (1), p.202). The other options are incorrect as they suggest addition, inversion, or scalar derivation which are not supported by the provided mathematical definition.  _Evidence:_ Lecture-Slides (1), p.201-202

**21. [Robot Control & Navigation / understand]** In the context of robot navigation, what is a primary difference between behavior-based navigation and map-based navigation?
   A. Map-based navigation requires the robot to know its position at every time step if the map is known, whereas behavior-based navigation (such as following a wall) does not necessarily require localization. (correct)
   B. Behavior-based navigation relies on pre-computed smooth trajectories using line and circle segments, while map-based navigation uses odometry for all movements.
   C. Map-based navigation is only possible in environments where the robot can detect its goal location without any sensors.
   D. Behavior-based navigation requires a global map representation to avoid obstacles, whereas map-based navigation operates without a known environment.
   _Why:_ Behavior-based navigation, such as following the left wall, is an example of a method that can work in some environments without needing to know exactly where the robot is (Lecture-Slides (1), p.662-663). In contrast, map-based navigation assumes a known map and requires the robot to know its position at every time step (Lecture-Slides (1), p.664).  _Evidence:_ Lecture-Slides (1), p.661-665

**22. [Robot Control & Navigation / apply]** A robot is tasked with navigating through an environment where a map is already known. If the robot relies on 'map based navigation' rather than behavior-based methods like wall-following, what must be true for its operation at every time step?
   A. The robot must simply follow a pre-computed trajectory of straight lines and circles.
   B. The robot must know its current position within the map. (correct)
   C. The robot only needs to detect if it has reached the goal location.
   D. The robot can rely solely on detecting obstacles without updating its state.
   _Why:_ In map-based navigation, unlike behavior-based navigation (such as following a left wall), it is assumed that the map is known; however, for this method to function, the robot must know its position within that map at every time step (Lecture-Slides (1), p.664). Pre-computing trajectories (like Dubins car paths) refers to open-loop control and does not address the requirement of knowing one's position in a known map (Lecture-Slides (1), p.463). Detecting the goal or obstacles alone describes behavior-based navigation, which does not necessarily require a known map or continuous localization (Lecture-Slides (1), p.662, p.663).  _Evidence:_ Lecture-Slides (1), p.661-665

**23. [Sensors (Laser/Lidar) / remember]** Which of the following best describes how a LIDAR (Laser Detection and Ranging) sensor functions?
   A. It uses acoustic waves to measure distance over short ranges.
   B. It measures the time needed for an electromagnetic beam to complete a round-trip. (correct)
   C. It is a passive sensor that only measures energy coming from the environment.
   D. It relies on the propagation speed of sound to detect metallic targets.
   _Why:_ LIDAR (or Laser range finder) uses the time of flight of electromagnetic waves (specifically laser pulses/phase modulation) to determine distance by detecting the time needed for a reflected beam to complete a round-trip (Lecture-Slides (1), p.538; Lecture-Slides (1), p.541). 

Other options are incorrect because: 
- Acoustic waves are used by ultrasonic/sonar sensors, not LIDAR (Lecture-Slides (1), p.479).
- Laser range sensors are active sensors because they emit their own energy (Lecture-Slides (1), p.501).
- The propagation speed of electromagnetic signals is used for LIDAR, whereas the propagation speed of sound is characteristic of ultrasonic/sonar sensors (Lecture-Slides (1), p.533; Lecture-Slides (1), p.534).  _Evidence:_ Lecture-Slides (1), p.531-534; Lecture-Slides (1), p.538-541

**24. [Map Representation & Topology / understand]** In a topological decomposition map representation, what do the nodes and edges specifically represent?
   A. Nodes represent connectivity and edges represent location
   B. Nodes represent location and edges represent connectivity (correct)
   C. Nodes represent metric distances and edges represent environmental scales
   D. Nodes represent obstacles and edges represent free space
   _Why:_ In topological decomposition, the nodes represent a specific location and the edges represent the connectivity between those locations (Lecture-Slides (1), p.694).  _Evidence:_ Lecture-Slides (1), p.694-697

**25. [Map Representation & Topology / analyze]** When analyzing different levels of environmental modeling features, which of the following best describes the trade-off encountered when using high-level features compared to low-level geometric features?
   A. High-level features provide a large volume of data with low distinctiveness, making them harder to process than low-level features.
   B. High-level features result in a greater number of ambiguities because they filter out too much useful information.
   C. High-level features offer high distinctiveness and low data volume but may lack sufficient information for complete modeling. (correct)
   D. Low-level geometric features provide higher distinctiveness than high-level features, reducing the overall complexity of the map.
   _Why:_ High-level features (such as doors or landmarks like the Eiffel Tower) are characterized by a low volume of data and high distinctiveness, which helps in reducing ambiguities; however, they may not provide enough information for complete environmental modeling. In contrast, low-level geometric features (like lines) have a medium volume of data and average distinctiveness, and while they filter useful information, they still contain ambiguities (Lecture-Slides (1), p.688).  _Evidence:_ Lecture-Slides (1), p.688-693

**26. [Feature Extraction & Recognition / understand]** In the context of efficient object or scene recognition within a large database, how is a Vocabulary Tree constructed and utilized?
   A. The tree is built using hierarchical clustering, and each node in the tree is linked to a list of images that contain an instance of that specific node. (correct)
   B. The tree is built by mapping every image point directly to a high-dimensional descriptor space to find exact matches.
   C. The tree is constructed by comparing all keypoints between a test image and a scene to determine if an object is present.
   D. The tree is created by using the Inverted File system to represent each visual word as a single, unique image patch.
   _Why:_ To achieve efficient recognition in databases containing millions of images, a Vocabulary Tree is built via hierarchical clustering. This structure uses an Inverted File system where each node in the tree is associated with a list of images that contain an instance of that node (Lecture-Slides (1), p.589). The other options are incorrect because mapping points to descriptor space is the process of feature extraction (Lecture-Slides (1), p.590), and comparing keypoints describes the basic object recognition task rather than the vocabulary tree mechanism (Lecture-Slides (1), p.582).  _Evidence:_ Lecture-Slides (1), p.587-590

**27. [Feature Extraction & Recognition / apply]** If you are tasked with implementing an efficient system to find a specific object or scene within a database containing millions of images, which architectural component would best facilitate this search by associating tree nodes with lists of relevant images?
   A. The Bag of Words approach used for text retrieval analogies
   B. A hierarchical clustering method to build a Vocabulary Tree
   C. An Inverted File system where each node is linked to an image list (correct)
   D. A direct mapping of keypoints from the test image to a Desentially Space
   _Why:_ To efficiently recognize objects or scenes in a massive database (millions of images), one can build a Vocabulary Tree via hierarchical clustering and use an Inverted File system, where each node in the tree is associated with a list of images containing an instance of that node (Lecture-Slides (1), p.589). The Bag of Words approach (Lecture-Slides (1), p.585) is the conceptual framework for representing scenes as collections of words, but the Inverted File system is the specific mechanism described for efficient lookup in large databases. Direct mapping to descriptor space (Lecture-Slides (1), p.590) describes how features are extracted from a single image, not how the database search is optimized.  _Evidence:_ Lecture-Slides (1), p.587-590

**28. [Camera Models and Light Propagation / understand]** According to the assumptions used in the pinhole camera and thin lens models, which of the following is true regarding light rays?
   A. All rays originating from a single object point must intersect at a single point. (correct)
   B. Light rays are subject to interference when they cross paths.
   C. Every image point can be located anywhere within the 3D volume.
   D. The path taken by a ray from an object point to its image point is curved.
   _Why:_ The pinhole camera and thin lens models rely on three specific assumptions: all rays from an object point intersect in a single point, all image points lie on a plane, and the ray traveling from the object point to the image point is a straight line (1- Camera Basics and Light Propagation , p.41). Therefore, the idea that rays from one object point intersect at a single point is correct. The other options are incorrect because: intersecting rays do not influence each other according to geometric optics axioms (1- Camera Basics and Light Propagation , p.29); all image points must lie on a plane rather than being anywhere in a volume (1- Camera Basics and Light Propagation , p.41); and the ray is assumed to be a straight line (1- Camera Basics and Light Propagation , p.41).  _Evidence:_ 1- Camera Basics and Light Propagation , p.27-29; 1- Camera Basics and Light Propagation , p.39-42

**29. [Homogeneous Coordinates and Projective Geometry / apply]** A computer vision engineer is processing a 3D vector in homogeneous coordinates $\mathbf{u} = [4, 8, 2]^T$ to determine its position in the Euclidean plane. What are the corresponding Euclidean coordinates $(x, y)$ for this point?
   A. (4, 8)
   B. (0.5, 1)
   C. (2, 4) (correct)
   D. (8, 4)
   _Why:_ To convert from homogeneous coordinates to Euclidean coordinates, one must first normalize the vector by dividing the components by the third element $w$. In this case, for $\mathbf{u} = [4, 8, 2]^T$, the normalized vector is $[4/2, 8/2, 2/2]^T = [2, 4, 1]^T$ (2- Homogeneous Coordinates, p.18). The resulting Euclidean coordinates are $(x, y) = (u/w, v/w)$, which gives $(2, 4)$ (2- Homogeneous Coordinates, p.18). The option (4, 8) incorrectly uses the unnormalized values; (0.5, 1) is the result of dividing by the first component instead of the third; and (8, 4) swaps the $x$ and $y$ values.  _Evidence:_ 2- Homogeneous Coordinates, p.23-28

**30. [Camera Parameters: Extrinsics and Intrinsics / analyze]** When considering the process of mapping points from a 3D scene to a 2D sensor, what is the fundamental difference between how extrinsic and intrinsic parameters function during the inversion of the projection mapping?
   A. Extrinsic parameters describe the camera's pose in the world, while intrinsic parameters are not invertible due to the nature of central projection. (correct)
   B. Intrinsic parameters define the rotation and translation from world to camera coordinates, whereas extrinsic parameters handle the projection to the sensor.
   C. The transformation involving extrinsic parameters is non-invertible because it involves a scaling factor, unlike the intrinsic mapping.
   D. Extrinsic parameters provide an invertible transformation between the image plane and the sensor, while intrinsic parameters relate the camera origin to the world coordinates.
   _Why:_ Extrinsic parameters describe the pose of the camera in the world (rotation and translation) (3- Camera Parameters Extrinsics and Intrinsic, p.10, p.15). The intrinsic parameters involve the process of projecting points from the camera coordinate system to the sensor; while some parts of this process are invertible (like image plane to sensor), the central projection itself is not invertible (3- Camera Parameters Extrinsics and Intrinsic, p.18). Other options are incorrect because extrinsic parameters handle rotation/translation, not intrinsics (3- Camera Parameters Extrinics and Intrinsic, p.15), and intrinsic parameters do not define the camera's pose in the world (3- Camera Parameters Extrinsics and Intrinsic, p.10).  _Evidence:_ 3- Camera Parameters Extrinsics and Intrinsic, p.14-18; 3- Camera Parameters Extrinsics and Intrinsic, p.8-11
