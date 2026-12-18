# exam_multi

**1. [Camera Optics and Light Propagation / remember]** Which of the following are recognized models used to describe light propagation in physics?
   A. Geometric/ray optics, wave optics based on Maxwell’s equations, and particle/quantum optics (correct)
   B. Refraction, reflection, and the index of refraction
   C. The camera obscura model, the pinhole model, and the exposure triangle
   D. The intensity-based model, the photon-counting model, and the spectral-cube model
   _Why:_ According to the provided text, there are three models to describe light propagation in physics: Geometric or ray optics, Wave optics based on Maxwell’s equations, and Particle/quantum optics based on the wave–particle duality (1- Camera Basics and Light Propagation , p.27). The other options list specific phenomena within those models (like refraction), specific camera models (like pinhole), or concepts related to imaging (like intensity or exposure triangle) rather than the fundamental physics models for light propagation.  _Evidence:_ 1- Camera Basics and Light Propagation , p.27-29

**2. [Camera Optics and Light Propagation / apply]** A light ray travels from a vacuum into a glass block. Based on the principles of geometric optics, which of the following describes what will happen at the interface?
   A. The light ray will be reflected or refracted at the border (correct)
   B. The light ray will change its path to follow the slowest possible route
   C. The light ray will deviate from a straight line while inside the glass block
   D. Multiple rays from the same source will interfere with each other
   _Why:_ According to the axioms of geometric optics, at the border between two homogenous materials, light is either reflected (Fresnel reflection) or refracted (Snell's law) (1- Camera Basics and Light Propagation , p.29). The other options are incorrect because: light travels in a straight line within a homogenous material (1- Camera Basics and Light Propagation , p.29), light travels along the fastest path rather than the slowest (1- Camera Basics and Light Propagation , p.30), and intersecting light rays do not influence each other (1- Camera Basics and Light Propagation , p.29).  _Evidence:_ 1- Camera Basics and Light Propagation , p.27-29

**3. [Sensor Characteristics and Demosaicing / understand]** In the context of sensor characteristics, how is sensitivity defined?
   A. The smallest detectable change in the input signal
   B. The deviation from a null reading when an input is held constant
   C. The ratio of the change in output to the change in input (correct)
   D. The maximum deviation from the average during repeated measurements
   _Why:_ Sensitivity is defined as the ratio of the change in output to the change in input (Lecture-Slides (1), p.506). The other options describe different characteristics: 'the smallest detectable change' refers to resolution (Lecture-Slides (1), p.504); 'deviation from a null reading when an input is held constant' refers to drift (Lecture-Slides (1), p.475); and 'maximum deviation from the average during repeated measurements' refers to repeatability (Lecture-Slides (1), p.475).  _Evidence:_ Lecture-Slides (1), p.505-507; Lecture-Slides (1), p.471-475

**4. [Sensor Characteristics and Demosaicing / analyze]** A researcher is evaluating an ultrasonic sensor used for distance measurement and observes that its performance varies significantly depending on the angle at which the sound waves strike the target object. Which of the following best describes this phenomenon in the context of sensor characteristics?
   A. The sensor's accuracy is being influenced by the geometric relationship between the sensor and the object. (correct)
   B. The sensor's resolution is decreasing because the input signal is changing too rapidly.
   C. The sensor is experiencing systematic error due to a failure in the calibration of the piezo-electric receiver.
   D. The sensor's precision is being degraded by cross-sensitivity to environmental temperature changes.
   _Why:_ The provided text explicitly states that for an ultrasonic range sensor, 'Precision [is] influenced by angle to object' (Lecture-Slides (1), p.535). Therefore, the variation in performance based on the angle is a known characteristic affecting precision. The other options are incorrect because: 1) Resolution is defined as the smallest detectable change or minimum difference between two values (Lecture-Slides (1), p.475; Lecture-Slides (1), p.504), not by the speed of input changes; 2) Systematic errors are deterministic and can be modeled/predicted, such as calibration (Lecture-Slides (1), p.506), whereas the prompt describes a physical interaction with an object; and 3) While cross-sensitivity refers to sensitivity to other environmental parameters like temperature (Lecture-Slides (1), p.506), the specific issue described in the stem is related to the angle to the object.  _Evidence:_ Lecture-Slides (1), p.535-537; Lecture-Slides (1), p.471-475; Lecture-Slides (1), p.503-504; Lecture-Slides (1), p.505-507

**5. [Lens Aberrations and Artifacts / remember]** Which aberration is characterized by light at different wavelengths being projected to different points due to variations in the refractive index of glass?
   A. Astigmatism
   B. Chromatic aberration (correct)
   C. Vignetting
   D. Spherical aberration
   _Why:_ Chromatic aberration occurs because the index of refraction for glass varies slightly as a function of wavelength, meaning light at different wavelengths is focused with different focal lengths and not projected to the same point (1- Camera Basics and Light Propagation , p.57). Astigmatism refers to different focus points in vertical and horizontal directions (1- Camera Basics and Light Propagation , p.58). Vignetting refers to the fall off of brightness towards the edges of an image (1- Camera Basics and Light Propagation , p.60). Spherical aberration is caused by increased refraction of light rays when they strike a lens (1- Camera Basics and Light Propagation , p.56).  _Evidence:_ 1- Camera Basics and Light Propagation , p.53-58

**6. [Lens Aberrations and Artifacts / apply]** An engineer is analyzing a lens and observes that light rays entering at different wavelengths are being focused at different focal lengths, preventing all colors from projecting to the same point. Which aberration is causing this effect?
   A. Astigmatism
   B. Chromatic aberration (correct)
   C. Comatic aberration
   D. Spherical aberration
   _Why:_ The engineer's observation that light at different wavelengths is focused with a different focal length is the definition of chromatic aberration, which occurs because the index of refraction for glass varies as a function of wavelength (1- Camera Basics and Light Propagation , p.57). Astigmatism involves different focus points in vertical and horizontal directions (1- Camera Basics and Light Propagation , p.58). Comatic aberration is a combination of spherical aberration and astigmatism when rays strike the lens at an angle (1- Camera Basics and Light Propagation , p.59). Spherical aberration is caused by increased refraction when rays strike the lens (1- Camera Basics and Light Propagation , p.56).  _Evidence:_ 1- Camera Basics and Light Propagation , p.53-58

**7. [Homogeneous Coordinates and Projective Geometry / understand]** In the context of projective geometry and vanishing points, which of the following best describes how parallel lines behave when mapped via central projection?
   A. They remain parallel in the projected image.
   B. They intersect at a specific vanishing point. (correct)
   C. They are transformed into perpendicular lines.
   D. They are represented as single points at the origin.
   _Why:_ In projective geometry, specifically regarding vanishing points, all mapped parallel lines intersect at a vanishing point, which serves as the 'point at infinity' for those specific parallel lines (2- Homogeneous Coordinates, p.9).  _Evidence:_ 2- Homogeneous Coordinates, p.9-13

**8. [Homogeneous Coordinates and Projective Geometry / apply]** Given the homogeneous coordinate vector [4, 8, 2]^T, what are the corresponding Euclidean coordinates in the plane?
   A. [4, 8]
   B. [0.5, 1]
   C. [2, 4] (correct)
   D. [8, 4]
   _Why:_ To convert from homogeneous coordinates [u, v, w]^T to Euclidean coordinates [x, y], one must first normalize the vector by dividing by the third component (w), resulting in [u/w, v/w, 1]^T, and then extract the first two components. For the vector [4, 8, 2]^T, normalizing gives [4/2, 8/2, 2/2]^T = [2, 4, 1]^T. The resulting Euclidean coordinates are [2, 4] (2- Homogeneous Coordinates, p.18).  _Evidence:_ 2- Homogeneous Coordinates, p.9-13

**9. [Vanishing Points and Infinity in Projection / remember]** In the context of perspective projection and vanishing points, which of the following statements is true regarding how parallel lines are mapped?
   A. Parallel lines always maintain their parallel relationship in a pinhole camera projection.
   B. All lines that are parallel to each other intersect at a single vanishing point. (correct)
   C. The angle between two parallel lines remains unchanged after projection.
   D. Every direction in space corresponds to multiple different vanishing points.
   _Why:_ In perspective projection, all mapped parallel lines intersect at a vanishing point, which represents the 'point at infinity' for those specific parallel lines (2- Homogeneous Coordinates, p.9). This is visually demonstrated by railroad tracks appearing to converge at a single point on the horizon (2- Homogeneous Coordinates, p.8). The other options are incorrect because: parallel lines may not remain parallel in perspective projection (2- Homogeneous Coordinates, p.7); angles between lines change during projection (2- Homogeneous Coordinates, p.6); and every direction has exactly one vanishing point (2- Homogeneous Coordinates, p.9).  _Evidence:_ 2- Homogeneous Coordinates, p.9-13; 2- Homogeneous Coordinates, p.6-8

**10. [Vanishing Points and Infinity in Projection / understand]** In the context of perspective projection and vanishing points, which of the following best describes the relationship between parallel lines?
   A. Parallel lines always maintain their original angles after being mapped.
   B. Every direction in space is associated with exactly one vanishing point. (correct)
   C. All lines that are not parallel will eventually intersect at a single point at infinity.
   D. The size of objects remains constant because the mapping is length-preserving.
   _Why:_ In perspective projection, parallel lines are no longer parallel and instead intersect at a vanishing point, where each direction has exactly one corresponding vanishing point (2- Homogeneous Coordinates, p.9). The other options are incorrect because: angles between lines change in a pinhole camera (2- Homogeneous Coordinates, p.6); only lines that are parallel meet at a specific point at infinity (2- Homogeneous Coordinates, p.57/58); and the mapping is not length-preserving as object size is inversely proportional to distance (2- Homogeneous Coordinates, p.6).  _Evidence:_ 2- Homogeneous Coordinates, p.9-13; 2- Homogeneous Coordinates, p.6-8; 2- Homogeneous Coordinates, p.58-60

**11. [2D/3D Transformations and Matrices / apply]** A transformation is applied to a 3D object that includes rotation and translation, but no scaling or shearing is involved. How many total parameters are required to fully describe this specific rigid body transformation?
   A. 3 parameters
   B. 6 parameters (correct)
   C. 7 parameters
   D. 12 parameters
   _Why:_ A rigid body transformation in 3D consists of 3 translation parameters and 3 rotation parameters, totaling 6 parameters (2- Homogeneous Coordinates, p.29). The other options are incorrect because 3 parameters only cover either translation or rotation alone (2- Homogeneous Coordinates, p.26, p.27), 7 parameters describe a similarity transformation which includes scaling (2- Homogeneous Coordinates, p.30), and 12 parameters describe an affine transformation which includes scaling and shearing (2- Homogeneous Coordinates, p.30).  _Evidence:_ 2- Homogeneous Coordinates, p.29-32

**12. [2D/3D Transformations and Matrices / analyze]** Based on the hierarchical relationship between transformations, which statement best describes the relationship between an affine transformation and a projective transformation in terms of their geometric properties?
   A. An affine transformation is more constrained than a projective transformation because it preserves parallel lines, whereas a projective transformation contains additional parameters that allow parallel lines to no longer remain parallel. (correct)
   B. A projective transformation is a subset of affine transformations because all affine transformations are inherently angle-preserving.
   C. An affine transformation is more complex than a projective transformation because it requires 12 parameters compared to the 8 parameters used in a projective transformation.
   D. The difference between an affine and a projective transformation is that an affine transformation cannot be represented as a linear mapping using homogeneous coordinates.
   _Why:_ An affine transformation is described as having 12 parameters (3 translation + 3 rotation + 3 scale + 3 shear) and is characterized by the property that parallel lines remain parallel (2- Homogeneous Coordinates, p.30). In contrast, a projective transformation includes 3 additional parameters (the 'projective part') which are the reason why parallel lines may not stay parallel (2- Homogeneous Coordinates, p.31). Therefore, the affine transformation is more constrained because it lacks these specific parameters that allow for the loss of parallelism.  _Evidence:_ 2- Homogeneous Coordinates, p.29-32

**13. [Camera Calibration: Intrinsics and Extrinsics / understand]** Which of the following best describes the relationship between camera calibration and the knowledge of intrinsic parameters?
   A. A camera is considered uncalibrated if its intrinsic parameters are unknown. (correct)
   B. A camera is called a metric camera when its intrinsic parameters are known but not constant.
   C. The process of calibration refers specifically to determining the extrinsic rotation components $R$.
   D. Once the intrinsic parameters are determined, the camera is referred to as an uncalibrated camera.
   _Why:_ According to the provided text, if the intrinsic parameters are unknown, the camera is called uncalibrated (3- Camera Parameters Extrinsics and Intrinsic, p.70). The other options are incorrect because: a camera with known and unchanging intrinsics is called a metric camera (3- Camera Parameters Extrinsics and Intrinsic, p.70); camera calibration is the process of obtaining the intrinsics (3- Camera Parameters Extrinsics and Intrinsic, p.70); and once intrinsics are known, the camera is called calibrated (3- Camera Parameters Extrinsics and Intrinsic, p.70).  _Evidence:_ 3- Camera Parameters Extrinsics and Intrinsic, p.69-70

**14. [Camera Calibration: Intrinsics and Extrinsics / apply]** A researcher is setting up a camera system and determines that the intrinsic parameters are known and remain constant during the entire imaging process. How should this specific camera be classified?
   A. uncalibrated camera
   B. metric camera (correct)
   C. ideal camera
   D. affine camera
   _Why:_ If the intrinsic parameters of a camera are known and do not change, the camera is called a metric camera (3- Camera Parameters Extrinsics and Intrinsic, p.70). An uncalibrated camera refers to a case where intrinsics are unknown (3- Camera Parameters Extrinsics and Intrinsic, p.70). Ideal and affine refer to specific types of camera models based on which parameters are included in their calibration matrices, rather than the stability or known state of the intrinsic parameters (3- Camera Parameters Extrinsics and Intrinsic, p.69).  _Evidence:_ 3- Camera Parameters Extrinsics and Intrinsic, p.69-70

**15. [Camera Calibration: Intrinsics and Extrinsics / analyze]** A researcher is analyzing a camera model where the intrinsic parameters include the scaling factor $c$, the homogeneous coordinates $(x_H, y_H)$, and the skew/scaling factors $(m, s)$. Based on the provided camera classifications, which of the following best describes this camera's properties?
   A. It is an ideal camera because it includes all these intrinsic parameters but excludes distortion coefficients. (correct)
   B. It is a Euclidian camera because it incorporates both $c$ and $x_H, y_H$ along with $m$ and $s$.
   C. It is an affine camera because it focuses on the scaling and skew factors $m$ and $s$.
   D. It is a unit camera because it is defined by the presence of $X_0$, $R$, $c$, and $(x_H, y_H)$.
   _Why:_ The question specifies that the intrinsic parameters include $c$, $(x_H, y_H)$, and $(m, s)$. According to the camera classification, an ideal camera includes these specific parameters ($c, x_H, y_H, m, s$) but does not include distortion coefficients (unlike the general camera) (3- Camera Parameters Extrinsics and Intrinsic, p.68). The 'Euclidian' model is described as having $c$, $x_H, y_H$ and $m, s$ in some contexts, but specifically, the ideal camera matrix includes exactly these parameters with a total of 7 parameters (3- Camera Parameters Extrinsics and Intrinsic, p.69). An affine camera excludes $c$ and $x_H, y_H$ (3- Camera Parameters Extrinsics and Intrinsic, p.68), and a unit camera does not include $m$ and $s$ (3- Camera Parameters Extrinsics and Intrinsic, p.68).  _Evidence:_ 3- Camera Parameters Extrinsics and Intrinsic, p.69-70; 3- Camera Parameters Extrinsics and Intrinsic, p.67-68

**16. [Pinhole Model and Projection Mapping / remember]** In the pinhole camera model, which of the following best describes the relationship between the camera center and the image plane?
   A. The distance between the camera center and the image plane is a constant value. (correct)
   B. The camera center is located on the back wall of the camera box.
   C. The image plane acts as the intersection point for all light rays.
   D. The distance between the camera center and the image plane varies based on object distance.
   _Why:_ In the pinhole camera model, the distance between the camera center (or projection center) and the image plane is referred to as the camera constant (2- Homogeneous Coordinates, p.4; 3- Camera Parameters Extrinsics and Intrinsic, p.21). The camera center is the intersection point of rays, not located on the back wall (2- Homogeneous Coordinates, p.4), and while the image plane is where rays intersect, it is the back wall itself, not the center (2- Homogeneous Coordinates, p.4).  _Evidence:_ 2- Homogeneous Coordinates, p.1-5; 3- Camera Parameters Extrinsics and Intrinsic, p.19-25

**17. [Pinhole Model and Projection Mapping / apply]** A camera captures a scene containing several sets of parallel lines, such as long straight edges on a building. After the projection occurs through a pinhole camera model, which of the following describes the resulting geometric properties of these lines in the image?
   A. The lines will remain straight but may no longer be parallel to each other. (correct)
   B. The lines will remain both straight and parallel to each other.
   C. The lines will become curved due to the perspective transformation.
   D. The lines will remain straight, but their lengths will be preserved exactly.
   _Why:_ According to the pinhole camera model properties, the projection is line-preserving (straight lines stay straight) but not angle-preserving, meaning parallel lines in the 3D world may not remain parallel in the 2D image (2- Homogeneous Coordinates, p.6; 2- Homogeneous Coordinates, p.7). The other options are incorrect because the projection does not curve lines (it is line-preserving) and it is not length-preserving as object size is inversely proportional to distance (2- Homogeneous Coordinates, p.6).  _Evidence:_ 2- Homogeneous Coordinates, p.1-5; 2- Homogeneous Coordinates, p.6-8

**18. [Robotic Kinematics and DH Parameters / understand]** In the Denavit-Hartenberg parameterization for a robotic manipulator, which of the following correctly identifies how joint types determine variable parameters?
   A. The joint angle $\theta_i$ is the variable parameter for a prismatic joint
   B. The link length $a_i$ is the variable parameter for a revolute joint
   C. The link offset $d_i$ is the variable parameter for a prismatic joint (correct)
   D. The link twist $\alpha_i$ is the variable parameter for a revolute joint
   _Why:_ According to the DH parameterization rules, the type of joint determines which parameter is variable: for a prismatic joint, $d_i$ (the link offset) is the variable parameter, whereas for a revolute joint, $\theta_i$ (the joint angle) is the variable parameter (Lecture-Slides (1), p.143).  _Evidence:_ Lecture-Slides (1), p.142-143

**19. [Robotic Kinematics and DH Parameters / apply]** A robotic manipulator consists of a sequence of joints where the first three are revolute and the fourth is prismatic, with the fourth joint providing translation along the $x_2$ axis. Given this configuration, which of the following correctly identifies the variable parameter for the fourth joint?
   A. the joint angle $\theta_4$
   B. the link offset $d_4$ (correct)
   C. the link twist $\alpha_4$
   D. the link length $a_4$
   _Why:_ In a prismatic joint, the variable parameter is the link offset $d_i$ (Lecture-Slides (1), p.143). In the provided example of a manipulator with a prismatic fourth joint ($q_4$) translating along the $x_2$ axis, the translation occurs along the axis, making $d_4$ (or $q_4$) the variable parameter (Lecture-Slides (1), p.169). The joint angle $\theta_i$ is the variable for revolute joints (Lecture-Slides (1), p.143), while link length ($a_i$) and link twist ($\alpha_i$) are considered link parameters, not joint parameters (Lecture-Slides (1), p.142).  _Evidence:_ Lecture-Slides (1), p.142-143; Lecture-Slides (1), p.170-171

**20. [Robotic Kinematics and DH Parameters / analyze]** In a robotic manipulator where the fourth joint is prismatic and moves along the $x_2$ axis, which parameter in the Denavit-Hartenberg table must be variable to represent this motion?
   A. the link twist $\alpha_i$
   B. the link offset $d_i$ (correct)
   C. the link length $a_i$
   D. the joint angle $\theta_i$
   _Why:_ For a prismatic joint, the variable parameter is the link offset $d_i$ (Lecture-Slides (1), p.143). In the specific case of Example 3, where Joint 4 is described as a prismatic joint with translation along the $x_2$ axis, the DH table shows that $d_4 = q_4$, making $d_i$ the variable parameter (Lecture-Slides (1), p.169; Lecture-Slides (1), p.170). The other parameters like link length ($a_i$), link twist ($\alpha_i$), and joint angle ($\theta_i$) are not the defining variables for a prismatic joint's translation.  _Evidence:_ Lecture-Slides (1), p.142-143; Lecture-Slides (1), p.168-169; Lecture-Slides (1), p.170-171

**21. [Jacobians and Differential Motion / apply]** A robotic manipulator's end effector position is defined by $x = l_1\text{cos}(\theta_1) + l_2\text{cos}(\theta_1 + \theta_2)$ and $y = l_1\text{sin}(\theta_1) + l_2\text{sin}(\theta_1 + \theta_2)$. If the joint angles change by small amounts $\text{d}\theta_1$ and $\text{d}\theta_2$, which expression correctly represents the resulting differential change in the $x$-coordinate?
   A. $\text{d}x = -(l_1\text{sin}(\theta_1) + l_2\text{sin}(\theta_1 + \theta_2))\text{d}\theta_1 - l_2\text{sin}(\theta_1 + \theta_2)\text{d}\theta_2$ (correct)
   B. $\text{d}x = (l_1\text{cos}(\theta_1) + l_2\text{cos}(\theta_1 + \theta_2))\text{d}\theta_1 + l_2\text{cos}(\theta_1 + \theta_2)\text{d}\theta_2$
   C. $\text{d}x = -(l_1\text{sin}(\theta_1) + l_2\text{sin}(\theta_1 + \theta_2))\text{d}\theta_1 + l_2\text{sin}(\theta_1 + \theta_2)\text{d}\theta_2$
   D. $\text{d}x = (l_1\text{cos}(\theta_1) + l_2\text{cos}(\theta_1 + \theta_2))\text{d}\theta_1 - l_2\text{cos}(\theta_1 + \theta_2)\text{d}\theta_2$
   _Why:_ Based on the forward kinematics for a two-link planar manipulator, the differential change in position is derived by differentiating the position equations. The $x$-coordinate is $x = l_1\text{c}_1 + l_2\text{c}_{12}$. Differentiating with respect to $\theta_1$ and $\theta_2$ gives $\text{d}x = -(l_1\text{s}_1 + l_2\text{s}_{12})\text{d}\theta_1 - l_2\text{s}_{12}\text{d}\theta_2$, where $s_i = \text{sin}(\theta_i)$ and $s_{ij} = \text{sin}(\theta_i + \theta_j)$. The other options represent incorrect signs or the derivative for the $y$-coordinate.  _Evidence:_ Lecture-Slides (1), p.190-191

**22. [Robot Motion Planning and Control / understand]** In the functional architecture of an autonomous mobile robot, what is the correct sequence of information flow from perception to physical action?
   A. Perception provides a global map to Localization, which then sends a path to Motion Control.
   B. Localization provides an environment model to Cognition, which then directs Motion Control.
   C. Perception provides an environment model to Localization, which then provides position/global map to Cognition, which then provides a path to Motion Control. (correct)
   D. Cognition receives an environment model from Perception and directly outputs a path to the Real World Environment.
   _Why:_ According to the functional architecture for autonomous mobile robots, the flow begins with Perception receiving input from the environment and outputting an 'Environment Model / Local Map' to Localization (Lecture-Slides (1), p.461). Localization then outputs 'Position' / Global Map to Cognition (Lecture-Slides (1), p.461). Finally, Cognition outputs a Path to the Motion Control module, which represents physical action in the environment (Lecture-Slides (1), p.461).  _Evidence:_ Lecture-Slides (1), p.461-462

**23. [Robot Motion Planning and Control / apply]** A researcher is designing a kinematic controller for a new wheeled mobile robot. The goal is to ensure the robot follows a specific trajectory defined by velocity profiles over time. Which of the following best describes a primary difficulty the researcher will face when implementing this controller?
   A. The system's non-holonomic nature and MIMO characteristics (correct)
   B. The requirement to calculate the environment model from perception data
   C. The limitation of the robot's ability to move in structured environments
   D. The need to integrate force control and dynamics into every motion command
   _Why:_ The researcher will face difficulties because mobile robots are typically non-holonomic and MIMO (Multiple-Input Multiple-Output) systems (Lecture-Slides (1), p.462). While perception provides the environment model (Lecture-Slides (1), p.461) and dynamics are often not considered in many controllers (Lecture-Slides (1), p.462), the fundamental difficulty of the motion control task itself stems from the non-holonomic and MIMO nature of these robots. The idea that they are restricted to structured environments is incorrect, as mobile robots are used for exploration and larger working areas (Lecture-Slides (1), p.12).  _Evidence:_ Lecture-Slides (1), p.461-462

**24. [Sensors: Laser Range and LiDAR / remember]** Which of the following best describes the primary mechanism used by LiDAR (Light Detection and Ranging) for distance measurement?
   A. Measuring the time needed for a round-trip of electromagnetic waves (correct)
   B. Measuring the propagation speed of acoustic waves bouncing off targets
   C. Calculating position based on the difference between a roving receiver and a base station
   D. Using a rotating mirror to detect the intensity of reflected light
   _Why:_ LiDAR (or Laser Range Finders) uses Time of Flight (TOF) of electromagnetic waves to measure distance. Specifically, the receiver detects the time needed for the round-trip of the beam (Lecture-Slides (1), p.541). The option regarding acoustic waves refers to Sonar or Ultrasonic sensors (Lecture-Slides (1), p.533; p.540). The option regarding a base station and roving receiver describes Differential GPS (dGPS) (Lecture-Slides (1), p.531). While some laser scanners use rotating mirrors for sweeping, the fundamental measurement principle is the time of flight of the beam (Lecture-Slides (1), p.541).  _Evidence:_ Lecture-Slides (1), p.538-541; Lecture-Slides (1), p.531-534

**25. [Sensors: Laser Range and LiDAR / understand]** Which of the following best describes a key difference between ultrasonic sensors and laser range sensors regarding their physical properties?
   A. Ultrasonic sensors use electromagnetic waves, whereas laser range sensors rely on the propagation of sound.
   B. Laser range sensors are generally more expensive and delicate than ultrasonic sensors. (correct)
   C. The propagation speed of sound is significantly faster than that of electromagnetic signals.
   D. Ultrasonic sensors provide a medium range for detection, while laser range sensors are typically restricted to short ranges.
   _Why:_ Laser range sensors are described as expensive and delicate (Lecture-Slides (1), p.534). The other options are incorrect because: ultrasonic sensors use sound waves while laser sensors use electromagnetic waves (Lecture-Slides (1), p.533); electromagnetic signals travel one million times faster than sound (Lecture-Slides (1), p.534); and LIDAR (laser) is typically medium range, whereas sonar is often short range (Lecture-Slides (1), p.479).  _Evidence:_ Lecture-Slides (1), p.531-534; Lecture-Slides (1), p.538-541; Lecture-Slides (1), p.546-548

**26. [Map Representation and Topological Decomposition / understand]** In a topological decomposition of a map, what do the nodes and edges represent?
   A. The distances between landmarks and their orientation
   B. The connectivity between locations and specific locations themselves (correct)
   C. Geometric boundaries of obstacles and the paths around them
   D. Probability distributions of robot poses and occupancy levels
   _Why:_ In topological decomposition, nodes represent locations and edges represent connectivity (Lecture-Slides (1), p.694). The alternative options describe other types of representations: orientation and distance relate to continuous metric maps (Lecture-Slides (1), p.684), geometric boundaries relate to line-based or cell decomposition (Lecture-Slides (1), p.689), and probability distributions/occupancy relate to discretized or occupancy grid maps (Lecture-Slides (1), p.684; Lecture-Slides (1), p.693).  _Evidence:_ Lecture-Slides (1), p.694-697

**27. [Map Representation and Topological Decomposition / analyze]** When evaluating a hybrid map representation that combines topological decomposition with metric information, how are the different scales of the environment structurally related?
   A. The connectivity between locations is represented by edges, while specific distances between these locations are provided as values. (correct)
   B. Nodes represent geometric features like lines and angles, while edges represent the continuous probability distribution of the robot's pose.
   C. The topological nodes contain high-level feature data with low distinctiveness, whereas the metric edges provide the raw sensor data for filtering.
   D. Every node in the hierarchy represents a fixed grid cell size, while the edges define the transitions between different occupancy levels.
   _Why:_ A hybrid representation using topological decomposition and metric information uses nodes to represent different environmental scales (entities) and edges to represent relationships and values, such as distances (e.g., Eiffel Tower to Bridge is $\sim 400\text{ m}$) (Lecture-Slides (1), p.697). The other options are incorrect because: nodes in a topological map represent locations/connectivity, not just lines and angles (Lecture-Slides (1), p.694); high-level features actually have high distinctiveness and low volume of data (Lecture-Slides (1), p.688); and the metric component in a hybrid map refers to distance/information between nodes rather than redefining every node as a fixed grid cell.  _Evidence:_ Lecture-Slides (1), p.688-693; Lecture-Slides (1), p.694-697

**28. [Feature Extraction and Object Recognition / remember]** In the process of feature extraction, what does the mapping of white circular markers from an image to black dots in a 'Descriptors Space' represent?
   A. The transformation of local image features into numerical descriptors (correct)
   B. The hierarchical clustering of visual words into a vocabulary tree
   C. The geometric verification of spatial relationships between keypoints
   D. The calculation of divergence between RGB and HSL histograms
   _Why:_ The mapping process, where white circular markers (representing detected keypoints) from an image are pointed to specific black dots in the Descriptors Space, represents the transformation of local image features into numerical descriptors in a feature space (Lecture-Slides (1), p.590). The other options refer to different concepts: hierarchical clustering is used for building vocabulary trees (Lecture-Slides (1), p.589), geometric verification is used to check spatial consistency (Lecture-Slides (1), p.612), and histogram divergence is a criterion for image similarity (Lecture-Slides (1), p.613).  _Evidence:_ Lecture-Slides (1), p.587-590

**29. [Feature Extraction and Object Recognition / apply]** When implementing an efficient system for searching for a specific object within a database containing millions of images, how can the inverted file system be utilized in conjunction with a vocabulary tree?
   A. By using the inverted file to store only the highest-level black diamond root nodes.
   B. By associating each node in the hierarchy tree with a list of images that contain an instance of that specific node. (correct)
   C. By calculating the divergence between RGB and HSL histograms for every image associated with a leaf node.
   D. By ensuring that the spatial relationships between features are preserved within each node's image list.
   _Why:_ To achieve efficient place or object recognition in large databases, a Vocabulary Tree is built via hierarchical clustering. The inverted file system works by associating each node in this tree with a list of images that contain an instance of that specific node (Lecture-Slides (1), p.589). The other options are incorrect because: the inverted file associates nodes with image lists, not just root nodes (p.589); histogram divergence is used for comparing image similarity in different approaches (p.613); and the visual vocabulary/Bag of Words approach specifically discards spatial relationships between features (p.612).  _Evidence:_ Lecture-Slides (1), p.587-590

**30. [Camera Parameters and Projection / apply]** A researcher is performing camera calibration to determine the 11 parameters of a homogeneous projection matrix. If they have already successfully determined the rotation and translation between the world coordinate system and the camera coordinate system, which of the following best describes the remaining task regarding the intrinsic parameters?
   A. The researcher must compute the non-invertible central projection mapping.
   B. The researcher must identify the 6 extrinsic parameters to complete the matrix.
   C. The researcher must determine the 5 remaining intrinsic parameters such as the principal point and camera constant. (correct)
   D. The researcher must establish the relationship between the sensor coordinate system and the object coordinate system.
   _Why:_ The homogeneous projection matrix contains a total of 11 parameters, which are split into 6 extrinsic parameters and 5 intrinsic parameters (3- Camera Parameters Extrinsics and Intrinsic, p.42, p.43). Since the researcher has already determined the rotation and translation (which constitute the extrinsic part), they must find the remaining 5 intrinsic parameters. These intrinsic parameters include values like the camera constant and principal point (3- Camera Parameters Extrinsics and Intrinsic, p.40). The central projection is a non-invertible part of the process (3- Camera Parameters Extrinsics and Intrinsic, p.18), and the extrinsic parameters (rotation and translation) have already been addressed in the stem.  _Evidence:_ 3- Camera Parameters Extrinsics and Intrinsic, p.38-44; 3- Camera Parameters Extrinsics and Intrinsic, p.14-18
