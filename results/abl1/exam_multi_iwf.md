# exam_multi_iwf

**1. [Camera Sensor & Light Physics / remember]** In the context of camera sensor operation, how is light intensity related to photons?
   A. Intensity is proportional to the number of photons reaching the sensor pixel (correct)
   B. Intensity is determined by the size of the lens aperture relative to the photon wavelength
   C. Intensity represents the speed at which photons are converted into electric charge
   D. Intensity is an inverse function of the total number of photons hitting the sensor
   _Why:_ The intensity of light is directly proportional to the number of photons that reach the sensor pixel (1- Camera Basics and Light Propagation , p.71).  _Evidence:_ 1- Camera Basics and Light Propagation , p.70-74

**2. [Image Formation & Artifacts / understand]** What is a characteristic consequence of the demosaicing process when interpolating missing color values?
   A. The creation of sharper edges in the final image
   B. The occurrence of errors around edges (correct)
   C. The direct mapping of 3D world coordinates to pixel coordinates
   D. The reduction of blurring through an aperture
   _Why:_ Demosaicing is the process of interpolating missing color values to obtain RGB values for all pixels. This interpolation leads to errors that occur around edges (1- Camera Basics and Light Propagation, p.16).  _Evidence:_ 1- Camera Basics and Light Propagation , p.15-17

**3. [Light Propagation Models / remember]** Which of the following is one of the three models used in physics to describe light propagation?
   A. Particle/quantum optics based on wave–particle duality (correct)
   B. Electromagnetic interference modeling
   C. Refractive index perturbation theory
   D. Stochastic photon scattering
   _Why:_ There are three specific models used to describe light propagation in physics: Geometric or ray optics, Wave optics based on Maxwell’s equations, and Particle/quantum optics based on the wave–particle duality (1- Camera Basics and Light Propagation, p.27). The other options are not listed as part of these three fundamental models.  _Evidence:_ 1- Camera Basics and Light Propagation , p.27-29

**4. [Pinhole Camera Model & Aperture / understand]** When using a lens to approximate a pinhole camera model, what is the relationship between the beam's path and the resulting imaging error?
   A. The error increases as the beam passes further away from the center of the lens. (correct)
   B. The error decreases as the beam passes further away from the center of the lens.
   C. The error remains constant regardless of how far the beam passes from the center.
   D. The error is present when the beam passes directly through the center of the lens.
   _Why:_ In a lens approximation of a pinhole camera, the further away a light beam passes from the center of the lens, the larger the error becomes (1- Camera Basics and Light Propagation, p.39).  _Evidence:_ 1- Camera Basics and Light Propagation , p.39-42

**5. [Pinhole Camera Model & Aperture / apply]** A photographer is attempting to reduce image blur by adjusting the camera's aperture. Based on the mechanics of a pinhole camera model, what is the physical consequence of choosing a smaller aperture size?
   A. The light intensity reaching the sensor will decrease, potentially requiring longer exposure times. (correct)
   B. The error caused by rays passing far from the center of the lens will increase.
   C. The image scale will be altered because the relationship between object and image height changes.
   D. The number of rays from an object point that can enter the camera will increase.
   _Why:_ A smaller aperture (a smaller 'pinhole size') reduces the amount of light entering the camera. According to the pinhole camera model, a small hole produces a sharp image but requires large exposure times because less light is available (1- Camera Basics and Light Propagation , p.37). Reducing the aperture increases the f-number, which corresponds to a smaller physical diameter (1- Camera Basics and Light Propagation , p.43). The other options are incorrect because: reducing the aperture actually helps limit the error from rays passing far from the center (1- Camera Basics and Light Propagation , p.39), it does not change the geometric scale ratio (1- Camera Basics and Light Propagation , p.36), and a smaller opening restricts rather than increases the number of rays entering (1- Camera Basics and Light Propagation , p.33).  _Evidence:_ 1- Camera Basics and Light Propagation , p.39-42; 1- Camera Basics and Light Propagation , p.35-38; 1- Camera Basics and Light Propagation , p.43-44; 1- Camera Basics and Light Propagation , p.30-34

**6. [Optical Aberrations & Vignetting / remember]** Which type of aberration is characterized by a reduction in brightness towards the edges of an image?
   A. Astigmatism
   B. Vignetting (correct)
   C. Chromatic aberration
   D. Distortion
   _Why:_ Vignetting is defined as the phenomenon where the brightness of the image falls off towards the edge of the image (1- Camera Basics and Light Propagation , p.60). Astigmatism refers to different focus points in vertical and horizontal directions (1- Camera Basics and Light Propagation , p.58), chromatic aberration is caused by the index of refraction varying with wavelength (1- Camera Basics and Light Propagation , p.57), and distortion is a deviation from rectilinear projection (1- Camera Basics and Light Propagation , p.55).  _Evidence:_ 1- Camera Basics and Light Propagation , p.53-58; 1- Camera Basics and Light Propagation , p.59-63

**7. [Optical Aberrations & Vignetting / analyze]** If an imaging system exhibits a combination of spherical aberration and astigmatism specifically when incoming light rays strike the lens at an angle to the optical axis, which type of aberration is being observed?
   A. Comatic aberration (correct)
   B. Chromatic aberration
   C. Distortion
   D. Vignetting
   _Why:_ Comatic aberration (also known as Coma) is defined as the combination of spherical aberration and astigmatism that occurs when incoming rays strike the lens at an angle to the optical axis (1- Camera Basics and Light Propagation , p.59). Chromatic aberration refers to different wavelengths focusing at different focal lengths due to variations in the index of refraction (1- Camera Basics and Light Propagation , p.57). Distortion is a deviation from rectilinear projection where straight lines do not remain straight (1- Camera Basics and Light Propagation , p.55). Vignetting refers to the fall off of brightness towards the edges of an image (1- Camera Basics and Light Propagation , p.60).  _Evidence:_ 1- Camera Basics and Light Propagation , p.53-58; 1- Camera Basics and Light Propagation , p.59-63

**8. [Spectral Properties & Reflectivity / remember]** In the context of albedo, what does an albedo value of 1 represent?
   A. the material acts as a black body
   B. the material reflects radiation (correct)
   C. the material absorbs incoming radiation
   D. the material allows light to pass through without reflection
   _Why:_ An albedo value of 1 indicates that the material reflects radiation (1- Camera Basics and Light Propagation, p.76), whereas a value of 0 represents a black body which absorbs radiation (1- Camera Basics and Light Propagation, p.76).  _Evidence:_ 1- Camera Basics and Light Propagation , p.75-81

**9. [Homogeneous Coordinates & Conversion / understand]** When representing an $n$-dimensional Euclidean point using homogeneous coordinates, how is the dimension of the coordinate vector structured?
   A. It uses a vector of dimension $n$.
   B. It uses a vector of dimension $n+1$. (correct)
   C. It uses a vector of dimension $n-1$.
   D. It uses a single scalar value.
   _Why:_ Homogeneous coordinates use an $(n+1)$-dimensional vector to represent an $n$-dimensional Euclidean point (2- Homogeneous Coordinates, p.14).  _Evidence:_ 2- Homogeneous Coordinates, p.14-18

**10. [Homogeneous Coordinates & Conversion / apply]** A point in 3D space is represented by the homogeneous coordinate vector $[4, 12, 8, 4]^T$. What are its corresponding Euclidean coordinates?
   A. [4, 12, 8]
   B. [1, 3, 2] (correct)
   C. [0.33, 1, 0.67]
   D. [4/4, 12/4, 8/4]
   _Why:_ To convert from a 4-element homogeneous vector $[U, V, W, T]^T$ to its 3-element Euclidean counterpart, one must divide the first three components by the fourth component ($T$), resulting in $[U/T, V/T, W/T]^T$ (2- Homogeneous Coordinates, p.20). Applying this to the vector $[4, 12, 8, 4]^T$, we calculate $4/4 = 1$, $12/4 = 3$, and $8/4 = 2$, yielding the Euclidean vector $[1, 3, 2]^T$ (2- Homogeneous Coordinates, p.20). The option [4, 12, 8] is incorrect as it fails to perform the division by $T$. The option [0.33, 1, 0.67] represents a different calculation ($U/T$ where $T=12$, etc.). The option [4/4, 12/4, 8/4] is an intermediate step of the math but does not represent the final coordinate values in standard notation.  _Evidence:_ 2- Homogeneous Coordinates, p.19-20; 2- Homogeneous Coordinates, p.14-18; 2- Homogeneous Coordinates, p.9-13

**11. [Projective Geometry & Vanishing Points / analyze]** In a pinhole camera model, which of the following best describes how geometric properties change during the mapping from 3D to 2D?
   A. The angles between intersecting lines remain constant while the lengths of segments are scaled inversely to distance.
   B. Straight lines are mapped to straight lines, but parallel lines may no longer remain parallel. (correct)
   C. Parallel lines maintain their parallelism, but the transformation fails to preserve the straightness of lines.
   D. Geometric properties including angles, lengths, and parallelism are all preserved during the mapping.
   _Why:_ The pinhole camera is line-preserving (straight lines stay straight), but it is not angle-preserving (angles between lines change) or length-preserving (size of objects is inversely proportional to distance) (2- Homogeneous Coordinates, p.6). Furthermore, in this model, parallel lines may not remain parallel and instead intersect at a vanishing point, which represents the 'point at infinity' (2- Homogeneous Coordinates, p.7; 2- Homogeneous Coordinates, p.9).  _Evidence:_ 2- Homogeneous Coordinates, p.6-8; 2- Homogeneous Coordinates, p.9-13

**12. [Projective Geometry & Vanishing Points / apply]** In a perspective projection being captured by a pinhole camera, what can be concluded about the relationship between a set of parallel lines in the 3D scene and their appearance in the projected image?
   A. The lines remain parallel in the image because the camera is line-preserving.
   B. The lines will intersect at a single vanishing point. (correct)
   C. The angle between any two lines in the set remains unchanged in the projection.
   D. The distance between the lines remains constant throughout the projection.
   _Why:_ In perspective projection (such as that performed by a pinhole camera), while straight lines are mapped to straight lines, parallel lines are no longer parallel; instead, all mapped parallel lines intersect at a single vanishing point, which represents their 'point at infinity' (2- Homogeneous Coordinates, p.7; 2- Homogeneous Coordinates, p.8; 2- Homogeneous Coordinates, p.9). The other options are incorrect because the camera is not angle-preserving (2- Homogeneous Coordinates, p.6) and size/distance is not preserved as it is inversely proportional to distance (2- Homogeneous Coordinates, p.6).  _Evidence:_ 2- Homogeneous Coordinates, p.6-8; 2- Homogeneous Coordinates, p.9-13; 2- Homogeneous Coordinates, p.23-28

**13. [2D/3D Transformations & Line Equations / apply]** Which of the following statements correctly describes the number of parameters required for an affine transformation, which preserves parallel lines but does not preserve angles?
   A. 15 parameters
   B. 6 parameters
   C. 7 parameters
   D. 12 parameters (correct)
   _Why:_ An affine transformation is characterized by preserving parallel lines while not necessarily preserving angles (2- Homogeneous Coordinates, p.30). This specific type of transformation requires 12 parameters, consisting of 3 translations, 3 rotations, 3 scales, and 3 sheers (2- Homogeneous Coordinates, p.30). A 6-parameter transformation describes a rigid body transformation (2- Homogeneous Coordinates, p.29), a 7-parameter transformation describes a similarity transformation (2- Homogeneous Coordinates, p.30), and a 15-parameter transformation describes a general projective transformation (2- Homogeneous Coordinates, p.31).  _Evidence:_ 2- Homogeneous Coordinates, p.29-32; 2- Homogeneous Coordinates, p.23-28; 2- Homogeneous Coordinates, p.33-35

**14. [2D/3D Transformations & Line Equations / analyze]** If an affine transformation is extended by three additional parameters to form a general projective transformation, how does the geometric property regarding parallel lines change?
   A. Parallel lines remain parallel because the transformation remains linear in projective coordinates.
   B. Parallel lines may no longer stay parallel due to the addition of the projective part. (correct)
   C. The transformation becomes angle-preserving, ensuring that parallel lines are maintained.
   D. Parallel lines intersect at a vanishing point for all directions.
   _Why:_ An affine transformation is characterized by the property that parallel lines remain parallel (2- Homogeneous Coordinates, p.30). However, a projective transformation is described as an affine transformation plus 3 additional parameters, and these specific three parameters are the reason that parallel lines may not stay parallel (2- Homogeneous Coordinates, p.31). While every direction has exactly one vanishing point where mapped parallel lines intersect (2- Homogeneous Coordinates, p.9), it is not true that all parallel lines from different directions intersect at a single common vanishing point.  _Evidence:_ 2- Homogeneous Coordinates, p.29-32; 2- Homogeneous Coordinates, p.9-13

**15. [Points and Lines at Infinity / understand]** In the context of projective geometry using homogeneous coordinates, which of the following best describes the relationship between parallel lines?
   A. Parallel lines remain equidistant and do not intersect in any coordinate system.
   B. Lines that are parallel to each other meet at a point at infinity. (correct)
   C. Parallel lines intersect at a unique vanishing point located in Euclidean space.
   D. The intersection of parallel lines is representable using infinite coordinates.
   _Why:_ In projective geometry and homogeneous coordinates, parallel lines are no longer considered non-intersecting; instead, they meet at a vanishing point, which is the 'point at infinity' for those lines (2- Homogeneous Coordinates, p.9; 2- Homogeneous Coordinates, p.57; 2- Homogeneous Coordinates, p.58). The other options are incorrect because: parallel lines do intersect in this system (2- Homogeneous Coordinates, p.9); the vanishing point is a point at infinity rather than a finite Euclidean point (2- Homogeneous Coordinates, p.9); and homogeneous coordinates allow us to represent these points at infinity using finite coordinates (2- Homogeneous Coordinates, p.11; 2- Homogeneous Coordinates, p.55).  _Evidence:_ 2- Homogeneous Coordinates, p.9-13; 2- Homogeneous Coordinates, p.58-60; 2- Homogeneous Coordinates, p.53-57

**16. [Camera Parameters: Extrinsics & Intrinsics / remember]** In the context of camera parameters, which of the following best describes what extrinsic parameters represent?
   A. The mapping of the scene in front of the camera to the pixels on the sensor
   B. The projection of 3D points from the camera coordinate system onto the image plane
   C. The pose of the camera within the world coordinate system (correct)
   D. The process of projecting points from the camera coordinate system to the sensor
   _Why:_ Extrinsic parameters describe the pose of the camera in the world (3- Camera Parameters Extrinsics and Intrinsic, p.10). The mapping of the scene to pixels describes intrinsic parameters (3- Camera Parameters Extrinsics and Intrinsic, p.10), and the projection/mapping process itself is associated with intrinsics (3- Camera Parameters Extrinsics and Intrinsic, p.18).  _Evidence:_ 3- Camera Parameters Extrinsics and Intrinsic, p.8-11

**17. [Camera Parameters: Extrinsics & Intrinsics / understand]** Regarding the transformation from the camera coordinate system to the sensor, which of the following statements accurately describes the nature of intrinsic parameters?
   A. The central projection process is an invertible transformation.
   B. Intrinsic parameters describe how the camera's pose is positioned within the world coordinate system.
   C. Intrinsic parameters include transformations that are not invertible, such as central projection. (correct)
   D. Intrinsic parameters represent the rotation and translation between the world and camera coordinate systems.
   _Why:_ Intrinsic parameters involve the process of projecting points from the camera coordinate system to the sensor. While some transformations, such as those from the image plane to the sensor, are invertible, the central projection itself is not invertible (3- Camera Parameters Extrinsics and Intrinsic, p.18). The description of the camera's pose in the world refers to extrinsic parameters (3- Camera Parameters Extrinsics and Intrinsic, p.10), and the rotation and translation between coordinate systems also falls under extrinsics (3- Camera Parameters Extrinsics and Intrinsic, p.15).  _Evidence:_ 3- Camera Parameters Extrinsics and Intrinsic, p.8-11

**18. [Camera Calibration & DLT / apply]** A researcher is performing a Direct Linear Transform (DLT) to model an affine camera and needs to determine the total number of parameters required to define its homogeneous projection matrix.
   A. 6 parameters
   B. 7 parameters
   C. 9 parameters
   D. 11 parameters (correct)
   _Why:_ The homogeneous projection matrix for the DLT, which models the affine camera, contains 11 parameters in total. This includes 6 extrinsic parameters and 5 intrinsic parameters (3- Camera Parameters Extrinsics and Intrinsic, p.42). The other options refer to different camera models: 6 parameters is for the unit camera model, 7 parameters is for the ideal camera model, and 9 parameters is for the Euclidean camera model (3- Camera Parameters Extrinsics and Intrinsic, p.69).  _Evidence:_ 3- Camera Parameters Extrinsics and Intrinsic, p.38-44; 3- Camera Parameters Extrinsics and Intrinsic, p.69-70; 3- Camera Parameters Extrinsics and Intrinsic, p.45-49

**19. [Coordinate Mapping & Inversion / apply]** When performing the inversion of the mapping to reconstruct a point from its sensor coordinates, which of the following best describes the first step of the process?
   A. Mapping from the camera coordinate system $s$ back to the original world coordinate system $\mathbf{X}$
   B. Mapping from the sensor coordinate system $a$ to the camera coordinate system $s$ (correct)
   C. Mapping from the image plane coordinate system to the sensor coordinate system
   D. Applying a non-linear compensation for lens distortion
   _Why:_ The inversion of the mapping aims to map from sensor coordinates ($^a\mathbf{X}$) back to world coordinates ($\mathbf{X}$). According to the process described, the first step of this inversion is mapping from coordinate system $a$ to coordinate system $s$ ($^a\mathbf{X} \rightarrow ^s\mathbf{X}$) (3- Camera Parameters Extrinsics and Intrinsic, p.57). The other options are incorrect because: mapping from $s$ back to $\mathbf{X}$ is the second step (3- Camera Parameters Extrinsics and Intrinsic, p.57); mapping from image plane to sensor is part of the forward mapping process, not the inversion steps defined for $^a\mathbf{X} \rightarrow \mathbf{X}$ (3- Camera Parameters Extrinsics and Intrinsic, p.19); and compensation for non-linear effects is a consideration in the forward mapping step, whereas the inversion involves iterative solutions due to unknown factors (3- Camera Parameters and Extrinsics and Intrinsic, p.55, p.58).  _Evidence:_ 3- Camera Parameters Extrinsics and Intrinsic, p.55-57; 3- Camera Parameters Extrinsics and Intrinsic, p.58-62

**20. [Robotic Kinematics & DH Parameters / understand]** In the Denavit-Hartenberg parameterization, which of the following best describes how joint parameters are identified for different types of joints?
   A. The joint angle $\theta_i$ is the variable parameter for a prismatic joint.
   B. The link length $a_i$ is the variable parameter for a revolute joint.
   C. The link offset $d_i$ is the variable parameter for a prismatic joint. (correct)
   D. The link twist $\alpha_i$ is the variable parameter for a revolute joint.
   _Why:_ In DH parameterization, joints are classified as either prismatic or revolute. For a prismatic joint, the variable parameter is the link offset $d_i$. For a revolute joint, the variable parameter is the joint angle $\theta_i$. Therefore, identifying $d_i$ as the variable for a prismatic joint is correct (Lecture-Slides (1), p.143). The other options are incorrect because $\theta_i$ is the variable for revolute joints, not prismatic ones, and $a_i$ or $\alpha_i$ are considered link parameters rather than the primary joint variables used to define the motion of these specific joint types (Lecture-Slides (1), p.142).  _Evidence:_ Lecture-Slides (1), p.142-143

**21. [Robotic Kinematics & DH Parameters / apply]** In a robotic manipulator where the fourth joint is defined as a prismatic joint with translation along the $x_2$ axis, which DH parameter is specifically designated as the variable component?
   A. the link twist $\alpha_i$
   B. the link offset $d_i$ (correct)
   C. the joint angle $\theta_i$
   D. the link length $a_i$
   _Why:_ For a prismatic joint, the variable parameter is the link offset $d_i$ (Lecture-Slides (1), p.143). In the specific case of the manipulator described in Example 3, the fourth joint ($q_4$) is a prismatic joint with translation along the $x_2$ axis (Lecture-Slides (1), p.169), and its variable parameter within the DH table is $d_4 = q_4$ (Lecture-Slides (1), p.170). The other parameters listed, such as link length ($a_i$), link twist ($\alpha_i$), and joint angle ($\theta_i$), are either fixed or represent different types of motion/geometry.  _Evidence:_ Lecture-Slides (1), p.142-143; Lecture-Slides (1), p.168-169; Lecture-Slides (1), p.170-171

**22. [Homogeneous Transformations in Robotics / apply]** Given a sequence of coordinate transformations where frame {B} is expressed in frame {A} by the operator $^A_BT$ and frame {C} is expressed in frame {B} by the operator $^B_CT$, what is the correct expression for the transformation from frame {C} to frame {A}?
   A. $^A_CT = ^A_BT \times ^B_CT$ (correct)
   B. $^C_AT = ^B_CT \times ^A_BT$
   C. $^A_CT = ^B_CT \times ^A_BT$
   D. $^C_AT = ^A_BT \times ^B_CT$
   _Why:_ The composition of transformations between successive coordinate frames follows the rule that the transformation from frame C to frame A is found by multiplying the individual operators in order: $^A_CT = ^A_BT \times ^B_CT$. This represents the transformation from frame C expressed in frame A (Lecture-Slides (1), p.109).  _Evidence:_ Lecture-Slides (1), p.107-109

**23. [Homogeneous Transformations in Robotics / analyze]** Given a robotic arm sequence where transformation matrices are defined such that $^0T_1$ represents the link from base to joint 2, $^1T_2$ represents the link from joint 2 to joint 3, and $^2T_3$ represents the link from joint 3 to the end-effector, which expression correctly calculates the overall transformation from the base frame (0) to the end-effector frame (3)?
   A. $^3T_2 \times ^2T_1 \times ^1T_0$
   B. $^0T_1 + ^1T_2 + ^2T_3$
   C. $^0T_1 \times ^1T_2 \times ^2T_3$ (correct)
   D. $^0T_3 \times ^3T_2 \times ^2T_1
   _Why:_ The composition of homogeneous transformations for a multi-link robotic arm is achieved by multiplying the successive transformation matrices in order. To find the transformation from frame 0 to frame 3, one must multiply the individual transforms: $^0T_3 = ^0T_1 \times ^1T_2 \times ^2T_3$ (Lecture-Slides (1), p.137; Lecture-Slides (1), p.138; Lecture-Slides (1), p.109). The other options represent incorrect operations such as addition or reversing the order of composition.  _Evidence:_ Lecture-Slides (1), p.107-109; Lecture-Slides (1), p.136-138

**24. [Jacobians & Motion Control / apply]** A designer is implementing an open-loop motion control system for a mobile robot using pre-computed segments of straight lines and circles. Which of the following describes a significant drawback of this approach when the robot operates in a changing surroundings?
   A. The controller cannot adapt or correct the trajectory if changes occur in the environment. (correct)
   B. The pre-computed segments are inherently unable to represent circular motions.
   C. The system is unable to handle the non-holonomic constraints of the robot.
   D. The control law cannot be calculated because it requires real-time feedback.
   _Why:_ Open-loop control relies on a pre-computed trajectory (such as segments of lines and circles). A major disadvantage of this method is that it does not adapt or correct the trajectory if dynamical changes in the environment occur (Lecture-Slides (1), p.463). The other options are incorrect because: open-loop trajectories can include circular segments (Lecture-Slides (1), p.463); non-holonomic constraints and MIMO nature are characteristics of the robot that make control difficult, but not a specific drawback of the pre-computation itself (Lecture-Slides (1), p.462); and feedback control is a separate method from open-loop control (Lecture-Slides (1), p.464).  _Evidence:_ Lecture-Slides (1), p.463-465; Lecture-Slides (1), p.466-470; Lecture-Slides (1), p.461-462; Lecture-Slides (1), p.9-15

**25. [Jacobians & Motion Control / analyze]** When considering the implementation of an open-loop control strategy for a mobile robot following a pre-computed trajectory, which of the following represents a fundamental limitation of this approach?
   A. The controller cannot adjust the path if the environment changes dynamically. (correct)
   B. The trajectory computation is unable to account for non-holonomic constraints.
   C. The system lacks the ability to represent motion using circular or straight line segments.
   D. The control law cannot be formulated as a MIMO state feedback problem.
   _Why:_ An open-loop control strategy relies on a pre-computed trajectory (such as those made of lines and circles) and does not adapt or correct the trajectory if dynamical changes in the environment occur (Lecture-Slides (1), p.463). While mobile robots are typically non-holonomic MIMO systems (Lecture-Slides (1), p.462), this is a characteristic of the robot itself, not a specific disadvantage of the open-loop approach mentioned in the text. The open-loop method specifically uses segments like lines and circles (Lecture-Slides (1), p.463), and feedback control can be used to drive errors to zero using MIMO state feedback (Lecture-Slides (1), p.464).  _Evidence:_ Lecture-Slides (1), p.463-465; Lecture-Slides (1), p.461-462; Lecture-Slides (1), p.208-209

**26. [Robot Navigation & Planning / understand]** In the context of motion planning, what is the fundamental consequence of using a grid-based discretization for high-dimensional configuration spaces?
   A. The robot can no longer find a collision-free path between start and goal positions.
   B. The state space becomes impractically large due to exponential growth in dimensionality. (correct)
   C. The continuity problem is solved by providing infinite successors for each state.
   D. The robot's position is represented as a single point in a 2D workspace.
   _Why:_ Grid-based discretization leads to impractically large state spaces when the dimension of the C-space is greater than 6 because increasing the grid size cannot overcome the exponential growth caused by dimensionality (Lecture-Slides (1), p.302). The other options are incorrect because: motion planning still aims to find collision-free paths (Lecture-Slides (1), p.300); discretization is actually used to address the problem of infinite successors in continuous spaces (Lecture-Slides (1), p.301); and C-space dimensionality varies depending on the robot, such as 40D for a humanoid or 65-120D for a human model, not just 2D (Lecture-Slides (1), p.322).  _Evidence:_ Lecture-Slides (1), p.297-303; Lecture-Slides (1), p.322-324

**27. [Sensors: Laser Range & LiDAR / remember]** Which of the following best describes a key characteristic of LiDAR (Light Detection and Ranging) compared to ultrasonic sensors?
   A. It uses acoustic waves that scatter fast, limiting its range.
   B. It uses electromagnetic waves and operates at a medium range. (correct)
   C. It relies on the propagation speed of sound to measure distance.
   D. It is used for long-range detection of metallic targets.
   _Why:_ LiDAR (Light Detection and Ranging) uses electromagnetic waves and operates at a medium range (Lecture-Slides (1), p.479). In contrast, ultrasonic sensors use the propagation speed of sound (Lecture-Slides (1), p.533), and sonar/acoustic waves scatter fast, which limits their range (Lecture-Slides (1), p.479). RADAR is used for long-range detection of metallic targets (Lecture-Slides (1), p.479).  _Evidence:_ Lecture-Slides (1), p.476-479; Lecture-Slides (1), p.531-534; Lecture-Slides (1), p.538-541

**28. [Map Representation & Topology / understand]** In a topological decomposition used for map representation, what do the nodes and edges specifically represent?
   A. edges represent distances and nodes represent environmental scales
   B. nodes represent connectivity and edges represent locations
   C. nodes represent locations and edges represent connectivity (correct)
   D. nodes represent obstacles and edges represent traversable paths
   _Why:_ In topological decomposition, the map is represented such that nodes correspond to locations and edges correspond to the connectivity between those locations (Lecture-Slides (1), p.694). The other options are incorrect: while edges can represent distances in a hybrid representation (Lecture-Slides (1), p.697), the fundamental definition of topological decomposition identifies nodes as locations and edges as connectivity (Lecture-Slides (1), p.694); representing nodes as connectivity or edges as locations is a reversal of the correct definition; and while edges represent paths in a graph, the specific definition of topological decomposition provided focuses on location and connectivity (Lecture-Slides (1), p.694).  _Evidence:_ Lecture-Slides (1), p.694-697

**29. [Homogeneous Coordinates and Projective Geometry / apply]** A camera captures a scene where two paths that are parallel in the 3D Euclidean world appear to meet at a specific point on the image plane. If you are using homogeneous coordinates to represent this scene, how would you characterize this meeting point?
   A. It is a finite coordinate representing a standard Euclidean point.
   B. It is a vanishing point that acts as a point at infinity for those paths. (correct)
   C. It is an origin point where the $w$ component of the 3D vector is zero.
   D. It is a transformed coordinate where directions are mapped to a shared value.
   _Why:_ In projective geometry, parallel lines in the Euclidean plane are no longer considered parallel; instead, they intersect at a vanishing point. This vanishing point serves as the 'point at infinity' for those specific parallel lines (2- Homogeneous Coordinates, p.9). While points at infinity can be represented using finite coordinates in the homogeneous system (2- Homogeneous Coordinates, p.11), the conceptual role of the vanishing point is to represent the direction of the parallel lines as a point at infinity (2- Homogeneous Coordinates, p.9).  _Evidence:_ 2- Homogeneous Coordinates, p.9-13
