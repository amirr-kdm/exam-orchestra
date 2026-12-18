# exam_multi

**1. [Camera Sensor & Light Physics / remember]** In the context of how a camera sensor operates, which of the following best describes the relationship between light intensity and photons?
   A. Intensity is proportional to the number of photons reaching the sensor pixel (correct)
   B. Each photon is converted into multiple electric charges by the sensor element
   C. The energy of a photon is determined by the aperture size
   D. Intensity is determined solely by the amount of light reflected from the scene
   _Why:_ The correct answer is that intensity is proportional to the number of photons reaching the sensor pixel (1- Camera Basics and Light Propagation , p.71). The other options are incorrect because: each sensor element turns photons into electric charge, not multiple charges per photon (1- Camera Basics and Light Propagation , p.71); the energy of a photon is determined by the Planck constant and frequency/wavelength, not aperture size (1- Camera Basics and Light Propagation , p.70); and while reflected light is an external factor for intensity, camera-side factors like exposure time and aperture also determine intensity (1- Camera Basics and Light Propagation , p.72).  _Evidence:_ 1- Camera Basics and Light Propagation , p.70-74

**2. [Image Formation & Artifacts / understand]** When performing demosaicing to obtain RGB values for all pixels in an image, where are errors most likely to manifest?
   A. around edges (correct)
   B. in uniform areas of constant color
   C. only in the black and white luminance channel
   D. at the center of the sensor
   _Why:_ Demosaicing is the process of interpolating missing color values to obtain RGB values for all pixels. This interpolation process inherently leads to errors, which typically occur around edges (1- Camera Basics and Light Propagation , p.16).  _Evidence:_ 1- Camera Basics and Light Propagation , p.15-17

**3. [Light Propagation Models / remember]** Which of the following is one of the three physical models used to describe light propagation?
   A. Wave optics based on Maxwell’s equations (correct)
   B. Refractive index-based ray modeling
   C. Pinhole camera approximation
   D. Photon energy quantization
   _Why:_ The provided text explicitly states that there are three models to describe light propagation in physics: Geometric or ray optics, Wave optics based on Maxwell’s equations, and Particle/quantum optics based on the wave–particle duality (1- Camera Basics and Light Propagation , p.27). The other options refer to specific concepts like the pinhole model (1- Camera Basics and Light Propagation , p.40), photon energy (1- Camera Basics and Light Propagation , p.70), or refractive index (1- Camera Basics and Light Propagation , p.64), but they are not the names of the three fundamental light propagation models.  _Evidence:_ 1- Camera Basics and Light Propagation , p.27-29

**4. [Pinhole Camera Model & Aperture / understand]** In a lens-based camera system, how does the position of a light beam relative to the center of the lens affect the accuracy of the pinhole camera model approximation?
   A. The error increases as the beam passes further away from the center of the lens. (correct)
   B. The error decreases as the beam passes further away from the center of the lens.
   C. The error remains constant regardless of where the beam passes through the lens.
   D. The error depends only on the focal length and not the beam's path through the lens.
   _Why:_ The lens is considered an approximation of the pinhole model, and specifically, the further away a beam passes from the center of the lens, the larger the error in this approximation (1- Camera Basics and Light Propagation , p.39).  _Evidence:_ 1- Camera Basics and Light Propagation , p.39-42

**5. [Pinhole Camera Model & Aperture / apply]** A photographer decides to change the aperture setting on their lens from f/4.0 to f/11. According to the principles of aperture and light propagation, which of the following describes the most likely outcome for the image?
   A. The physical diameter of the opening will increase, resulting in much more light reaching the sensor.
   B. The image will become sharper because a smaller aperture reduces the error caused by rays passing far from the lens center. (correct)
   C. The exposure time required will decrease because the f/11 setting allows more light to pass through the lens.
   D. The camera will transition from an approximation of a pinhole model back to a true camera obscura.
   _Why:_ Increasing the f-stop value from f/4.0 to f/11 means the aperture diameter decreases (the aperture is the 'pinhole size') (1- Camera Basics and Light Propagation , p.43). Using a smaller aperture helps limit the error in the lens approximation, as rays passing further from the center of the lens create larger errors (1- Camera Basics and Light Propagation , p.39). Therefore, a smaller opening (f/11) is more likely to produce a sharper image by reducing this error. The other options are incorrect because: increasing the f-number decreases the diameter (1- Camera Basics and Light Propagation , p.43); a smaller aperture results in less light, meaning exposure time must increase, not decrease (1- Camera Basics and Light Propagation , p.44); and the lens is always an approximation of the pinhole model regardless of the aperture size (1- Camera Basics and Light Propagation , p.39).  _Evidence:_ 1- Camera Basics and Light Propagation , p.39-42; 1- Camera Basics and Light Propagation , p.43-44

**6. [Optical Aberrations & Vignetting / remember]** Which of the following best describes the phenomenon known as vignetting?
   A. The brightness of an image decreases towards its edges (correct)
   B. A different focus point occurs in the vertical and horizontal directions
   C. Light at different wavelengths are projected to different points
   D. Straight lines in a scene appear curved in the resulting image
   _Why:_ Vignetting is defined as the phenomenon where the brightness of the image falls off towards the edge of the image (1- Camera Basics and Light Propagation , p.60). Other options describe different aberrations: different focus points in vertical/horizontal directions describes astigmatism (1- Camera Basics and Light Propagation , p.58); light at different wavelengths being projected to different points describes chromatic aberration (1- Camera Basics and Light Propagation , p.57); and the deviation of straight lines from rectilinear projection describes distortion (1- Camera Basics and Light Propagation , p.55).  _Evidence:_ 1- Camera Basics and Light Propagation , p.53-58; 1- Camera Basics and Light Propagation , p.59-63

**7. [Optical Aberrations & Vignetting / analyze]** If an imaging system experiences a phenomenon where light rays striking the lens at an angle to the optical axis result in a combination of both astigmatism and spherical aberration, which aberration is being observed?
   A. Comatic aberration (correct)
   B. Chromatic aberration
   C. Distortion
   D. Vignetting
   _Why:_ Comatic aberration (or coma) is specifically defined as the combination of spherical aberration and astigmatism when incoming rays strike the lens at an angle to the optical axis (1- Camera Basics and Light Propagation , p.59). Chromatic aberration relates to wavelength-dependent refraction (1- Camera Basics and Light Propagation , p.57), distortion refers to deviations from rectilinear projection (1- Camera Basics and Light Propagation , p.55), and vignetting describes the falloff of brightness towards the image edges (1- Camera Basics and Light Propagation , p.60).  _Evidence:_ 1- Camera Basics and Light Propagation , p.53-58; 1- Camera Basics and Light Propagation , p.59-63

**8. [Spectral Properties & Reflectivity / remember]** In the context of albedo, what does an albedo value of 1 represent?
   A. The material acts as a black body
   B. The material reflects all radiation (correct)
   C. The material absorbs all radiation
   D. The material reflects no radiation
   _Why:_ An albedo value of 1 signifies that the material reflects all radiation (1- Camera Basics and Light Propagation , p.76), whereas a value of 0 represents a black body which does not reflect radiation (1- Camera Basics and Light Propagation , p.76).  _Evidence:_ 1- Camera Basics and Light Propagation , p.75-81

**9. [Homogeneous Coordinates & Conversion / understand]** How are homogeneous coordinates used to represent an $n$-dimensional Euclidean point?
   A. By using a vector with $n-1$ dimensions
   B. By using an $n+1$ dimensional vector (correct)
   C. By using a vector where all elements must be set to 1
   D. By using a vector that only contains the origin offset
   _Why:_ Homogeneous coordinates (H.C.) use an $n+1$ dimensional vector to represent an $n$-dimensional Euclidean point (2- Homogeneous Coordinates, p.14).  _Evidence:_ 2- Homogeneous Coordinates, p.14-18

**10. [Homogeneous Coordinates & Conversion / apply]** Given a point in 3D homogeneous coordinates represented by the vector $\mathbf{X} = [12, -6, 4, 2]^T$, what is its corresponding representation in Euclidean 3D space?
   A. [12, -6, 4]
   B. [6, -3, 2] (correct)
   C. [6, -3, 2, 1]
   D. [12, -6, 4, 1]
   _Why:_ To convert from 3D homogeneous coordinates $[U, V, W, T]^T$ to Euclidean coordinates, one must first normalize the vector by dividing the components $U, V,$ and $W$ by the fourth component $T$, which results in a 3-element vector $[U/T, V/T, W/T]^T$ (2- Homogeneous Coordinates, p.20). In this case, dividing each of the first three components by 2 gives: $12/2 = 6$, $-6/2 = -3$, and $4/2 = 2$. Thus, the Euclidean vector is $[6, -3, 2]^T$ (2- Homogeneous Coordinates, p.20).  _Evidence:_ 2- Homogeneous Coordinates, p.19-20

**11. [Projective Geometry & Vanishing Points / analyze]** In a pinhole camera model using perspective projection, what can be inferred about how the properties of parallel lines in 3D space are transformed during the mapping process?
   A. Parallel lines remain parallel in the projected image because the transformation is line-preserving.
   B. The angles between sets of parallel lines are preserved, even if their lengths change.
   C. Lines that are parallel in 3D space may no longer appear parallel and instead intersect at a specific vanishing point. (correct)
   D. Each set of parallel lines will map to multiple distinct points at infinity depending on their distance from the camera.
   _Why:_ In perspective projection (such as a pinhole camera), while straight lines are mapped to straight lines (line-preserving), parallel lines may not remain parallel and can instead intersect at a vanishing point, which represents their 'point at infinity' (2- Homogeneous Coordinates, p.6; 2- Homogeneous Coordinates, p.7; 2- Homogeneous Coordinates, p.9). The other options are incorrect because: the transformation is not length-preserving or angle-preserving (2- Homogeneous Coordinates, p.6); and every direction has exactly one vanishing point, rather than multiple points for a single set of parallel lines (2- Homogeneous Coordinates, p.9).  _Evidence:_ 2- Homogeneous Coordinates, p.6-8; 2- Homogeneous Coordinates, p.9-13

**12. [Projective Geometry & Vanishing Points / apply]** In a perspective projection through a pinhole camera, what happens to a set of lines that are parallel in the 3D scene?
   A. They remain parallel in the projected image.
   B. They converge at a single vanishing point. (correct)
   C. they maintain their original angle relative to each other.
   D. They are mapped to straight lines that never intersect.
   _Why:_ In a perspective projection (such as that of a pinhole camera), parallel lines are no longer parallel in the projected image; instead, all mapped parallel lines intersect at a specific vanishing point, which represents their 'point at infinity' (2- Homogeneous Coordinates, p.7, p.8, p.9). While straight lines stay straight (line-preserving property), their parallelism is not preserved (2- Homogeneous Coordinates, p.6, p.7).  _Evidence:_ 2- Homogeneous Coordinates, p.6-8; 2- Homogeneous Coordinates, p.9-13

**13. [2D/3D Transformations & Line Equations / apply]** A robotics engineer is modeling a transformation that includes rotation, translation, and scaling for a 3D object. How many total parameters are required to fully define this similarity transformation?
   A. 6 parameters
   B. 7 parameters (correct)
   C. 12 parameters
   D. 15 parameters
   _Why:_ A similarity transformation in 3D is defined by 7 parameters, which consist of 3 for translation, 3 for rotation, and 1 for scale (2- Homogeneous Coordinates, p.30). A 6-parameter transformation describes a rigid body transformation (2- Homogeneous Coordinates, p.29), a 12-parameter transformation describes an affine transformation (2- Homogeneous Coordinates, p.30), and a 15-parameter transformation describes a general projective transformation (2- Homogeneous Coordinates, p.31).  _Evidence:_ 2- Homogeneous Coordinates, p.29-32

**14. [2D/3D Transformations & Line Equations / analyze]** When analyzing the relationship between different types of transformations in 3D space, which statement correctly describes how the addition of specific parameters changes the geometric properties of the mapping?
   A. Adding 3 parameters to a similarity transformation results in an affine transformation where parallel lines are no longer preserved.
   B. Adding 3 parameters to an affine transformation creates a projective transformation that allows parallel lines to intersect at vanishing points. (correct)
   C. Adding 1 parameter to a rigid-body transformation creates a similarity transformation that maintains the property of angle preservation.
   D. Adding 3 parameters to a rotation matrix results in a translation-only mapping that preserves all geometric properties.
   _Why:_ An affine transformation has 12 parameters (3 translation, 3 rotation, 3 scale, and 3 shear) and maintains the property that parallel lines remain parallel (2- Homogeneous Coordinates, p.30). A projective transformation adds 3 additional parameters to the affine model, totaling 15 parameters, and these specific parameters are the reason why parallel lines may no longer stay parallel, instead intersecting at vanishing points (2- Homogeneous Coordinates, p.31). The other options are incorrect because: adding 3 parameters to a similarity transformation (7 params) results in an affine transformation (12 params), but affine transformations *do* preserve parallel lines (2- Homogeneous Coordinates, p.30); adding 1 parameter to a rigid-body transformation (6 params) creates a similarity transformation (7 params) which is angle-preserving, but the question asks about the change in properties relative to the provided hierarchy; and adding parameters to a rotation matrix does not result in a translation-only mapping.  _Evidence:_ 2- Homogeneous Coordinates, p.29-32

**15. [Points and Lines at Infinity / understand]** In the context of projective geometry and homogeneous coordinates, which of the following best describes the relationship between parallel lines and points at infinity?
   A. Parallel lines remain equidistant and never intersect in the homogeneous coordinate system.
   B. All parallel lines meet at a single point at infinity. (correct)
   C. Each pair of parallel lines intersects at a unique finite vanishing point.
   D. Parallel lines only meet at infinity if they are perpendicular to the horizon line.
   _Why:_ In projective geometry using homogeneous coordinates, all parallel lines are represented as meeting at one point at infinity (2- Homogeneous Coordinates, p.57; 2- Homogeneous Coordinates, p.58). The vanishing point for a set of parallel lines is specifically identified as this 'point at infinity' (2- Homogeneous Coordinates, p.9).  _Evidence:_ 2- Homogeneous Coordinates, p.53-57; 2- Homogeneous Coordinates, p.58-60; 2- Homogeneous Coordinates, p.9-13

**16. [Camera Parameters: Extrinsics & Intrinsics / remember]** Which of the following best describes the role of extrinsic parameters in a camera system?
   A. They describe the mapping of the scene in front of the camera to the pixels on the sensor.
   B. They define the transformation between the origin of the world coordinate system and the camera coordinate system. (correct)
   C. They account for the deviation from the linear model during projection.
   D. They represent the process of projecting points from the camera coordinate system to the sensor.
   _Why:_ Extrinsic parameters describe the pose of the camera in the world, specifically involving the translation between the origin of the world coordinate system and the camera coordinate system (3- Camera Parameters Extrinsics and Intrinsic, p.15) and defining the center of projection/origin of the camera coordinate system (3- Camera Parameters Extrinsics and Intrinsic, p.14). The other options describe intrinsic parameters or modeling deviations: mapping scene to pixels is a function of intrinsic parameters (3- Camera Parameters Extrinsict and Intrinsic, p.10), deviation from the linear model refers to intrinsic properties (3- Camera Parameters Extrinsics and Intrinsic, p.9), and projecting points from camera coordinates to the sensor is part of the intrinsic process (3- Camera Parameters Extrinsics and Intrinsic, p.18).  _Evidence:_ 3- Camera Parameters Extrinsics and Intrinsic, p.14-18; 3- Camera Parameters Extrinsics and Intrinsic, p.8-11

**17. [Camera Parameters: Extrinsics & Intrinsics / understand]** Which of the following best describes the nature of intrinsic parameters in a camera system?
   A. They describe the rotation and translation between the world coordinate system and the camera coordinate system.
   B. They represent the process of projecting points from the camera coordinate system to the sensor. (correct)
   C. They define the pose and orientation of the camera within the global world frame.
   D. They are used to transform coordinates from the camera coordinate system back into the world coordinate system.
   _Why:_ Intrinsic parameters describe the mapping of the scene in front of the camera to the pixels on the sensor (3- Camera Parameters Extrinsics and Intrinsic, p.10), specifically involving the process of projecting points from the camera coordinate system to the sensor (3- Camera Parameters Extrinsics and Intrinsic, p.18). Options describing rotation/translation or the pose of the camera in the world refer to extrinsic parameters (3- Camera Parameters Extrinsics and Intrinsic, p.10, p.11).  _Evidence:_ 3- Camera Parameters Extrinsics and Intrinsic, p.8-11

**18. [Camera Calibration & DLT / analyze]** When analyzing the parameters required for an affine camera model using the Direct Linear Transform (DLT), which of the following best describes the distribution of parameters within the homogeneous projection matrix?
   A. The matrix contains 11 parameters in total, consisting of 6 extrinsic parameters and 5 intrinsic parameters. (correct)
   B. The matrix contains 11 parameters in total, consisting of 5 intrinsic parameters and 6 extrinsic parameters.
   C. The matrix contains 9 parameters in total, where 6 are extrinsic and 3 are intrinsic.
   D. The matrix contains 11 parameters in total, all of which are intrinsic parameters.
   _Why:_ For an affine camera model using the Direct Linear Transform (DLT), the homogeneous projection matrix contains 11 parameters in total. These are divided into 6 extrinsic parameters and 5 intrinsic parameters (3- Camera Parameters Extrinsics and Intrinsic, p.42; 3- Camera Parameters Extrinsics and Intrinsic, p.43). This is also reflected in the parameter count for the affine calibration matrix, which shows 11 parameters as 6 + 5 (3- Camera Parameters Extrinsics and Intrinsic, p.69).  _Evidence:_ 3- Camera Parameters Extrinsics and Intrinsic, p.67-68; 3- Camera Parameters Extrinsics and Intrinsic, p.38-44

**19. [Camera Calibration & DLT / apply]** A researcher is modeling an affine camera using the Direct Linear Transform (DLT) and needs to determine the total number of parameters required for the homogeneous projection matrix.
   A. 6 parameters
   B. 7 parameters
   C. 11 parameters (correct)
   D. 9 parameters
   _Why:_ The homogeneous projection matrix for an affine camera contains a total of 11 parameters. This is composed of 6 extrinsic parameters and 5 intrinsic parameters (3- Camera Parameters Extrinsics and Intrinsic, p.42; 3- Camera Parameters Extrinsics and Intrinsic, p.43). Specifically, the affine calibration matrix $\text{K}$ contains 5 parameters (3- Camera Parameters Extrinsics and Intrinsic, p.69).  _Evidence:_ 3- Camera Parameters Extrinsics and Intrinsic, p.38-44; 3- Camera Parameters Extrinsics and Intrinsic, p.69-70

**20. [Coordinate Mapping & Inversion / apply]** If you are performing the inversion of a mapping to reconstruct a point from its sensor coordinates, what is the correct sequence of steps to map from the sensor coordinate system $^a\textbf{X}$ back to the original world coordinate system $\textbf{X}$?
   A. First, map from the sensor coordinate system to the camera coordinate system ($^s\textbf{X}$), and then map from the camera coordinate system back to the original object coordinate system ($\textbf{X}$) (correct)
   B. First, map from the camera coordinate system to the sensor coordinate system, and then map from the sensor coordinate system to the world coordinate system
   C. First, apply the projection of the affine camera, and then consider non-linear effects
   D. First, map from the object coordinate system to the camera coordinate to determine the ray, and then back to the sensor system
   _Why:_ To invert the mapping from the sensor/image system ($^a\textbf{X}$) back to the world/object system ($\textbf{X}$), the process must follow two specific steps: first, mapping from coordinate system $a$ to coordinate system $s$ ($^a\textbf{X} \rightarrow ^s\textbf{X}$), and second, mapping from coordinate system $s$ back to the original coordinate system $\textbf{X}$ ($^s\textbf{X} \rightarrow \textbf{X}$) (3- Camera Parameters Extrinsics and Intrinsic, p.57).  _Evidence:_ 3- Camera Parameters Extrinsics and Intrinsic, p.55-57

**21. [Coordinate Mapping & Inversion / analyze]** When performing the inversion of the mapping to reconstruct a point from its image coordinates, which of the following best describes the nature and procedure of the process?
   A. The inversion is a direct calculation that does not depend on the specific coordinate of the point being transformed.
   B. The second step involves inverting the projective mapping, which allows for the full reconstruction of the 3D point's exact position.
   C. The inversion requires an iterative solution because the transformation depends on the coordinates of the point to be transformed. (correct)
   D. The first step of the inversion process is to map from the sensor coordinate system directly back to the original object coordinate system.
   _Why:_ The inversion of the mapping is a complex process where the general nature of the inversion requires an iterative solution because it depends on the coordinate of the point being transformed (3- Camera Parameters Extrins and Intrinsic, p.58). The first step involves mapping from the sensor system to the camera system ($^a\mathbf{X} \rightarrow ^s\mathbf{X}$), not directly back to the object system (3- Camera Parameters Extrins and Intrinsic, p.57). Furthermore, in the second step of the inversion (inverting the projective mapping), we cannot reconstruct the full 3D point, but only the ray passing through that 3D point (3- Camera Parameters Extrins and Intrinsic, p.60).  _Evidence:_ 3- Camera Parameters Extrinsics and Intrinsic, p.58-62; 3- Camera Parameters Extrinsics and Intrinsic, p.55-57

**22. [Robotic Kinematics & DH Parameters / understand]** In the Denavit-Hartenberg parameterization of a robotic manipulator, which parameter is considered a joint parameter that varies when a prismatic joint is used?
   A. link twist ($\alpha_i$)
   B. joint angle ($\theta_i$)
   C. link offset ($d_i$) (correct)
   D. link length ($a_i$)
   _Why:_ In DH parameterization, the parameters are divided into link parameters (length $a_i$ and twist $\alpha_i$) and joint parameters (offset $d_i$ and angle $\theta_i$). For a prismatic joint, the variable parameter is the link offset $d_i$, whereas for a revolute joint, the variable parameter is the joint angle $\theta_i$.  _Evidence:_ Lecture-Slides (1), p.142-143

**23. [Robotic Kinematics & DH Parameters / apply]** In a robotic manipulator chain where the fourth joint is a prismatic joint with translation along the $x_2$ axis, which Denavit-Hartenberg parameter is the variable component for this specific joint?
   A. the link twist $\alpha_4$
   B. the link offset $d_4$ (correct)
   C. the link length $a_4$
   D. the joint angle $\theta_4$
   _Why:_ For a prismatic joint, the variable parameter is the link offset $d_i$ (Lecture-Slides (1), p.143). In Example 3, which describes a manipulator with a prismatic joint $q_4$ translating along the $x_2$ axis, the DH parameter table explicitly shows that $d_4 = q_4$, making it the variable component (Lecture-Slides (1), p.169). The other parameters like $\alpha_4$ and $\theta_4$ are listed as constants (0) in this specific example (Lecture-Slides (1), p.170).  _Evidence:_ Lecture-Slides (1), p.142-143; Lecture-Slides (1), p.168-169; Lecture-Slides (1), p.170-171

**24. [Homogeneous Transformations in Robotics / apply]** A robotic manipulator consists of three successive links where the transformation from frame 0 to frame 1 is ${}^0T_1$, from frame 1 to frame 2 is ${}^1T_2$, and from frame 2 to frame 3 is ${}^2T_3$. Which expression correctly represents the total transformation from the base (frame 0) to the end-effector (frame 3)?
   A. ${}^0T_3 = {}^0T_1 \times {}^1T_2 \times {}^2T_3$ (correct)
   B. ${}^0T_3 = {}^3T_2 \times {}^2T_1 \times {}^1T_0$
   C. ${}^0T_3 = {}^3T_0 \times {}^2T_1 \times {}^1T_2$
   D. ${}^0T_3 = {}^0T_3 \times {}^1T_2 \times {}^2T_1$
   _Why:_ The transformation from the base to the end-effector is found by composing the individual transformations of each link in sequence. According to the composition rule for homogeneous transforms, ${}^0T_3 = {}^0T_1 \times {}^1T_2 \times {}^2T_3$ (Lecture-Slides (1), p.137; Lecture-Slides (1), p.138). The other options represent incorrect orders of multiplication or incorrect frame relationships.  _Evidence:_ Lecture-Slides (1), p.136-138

**25. [Homogeneous Transformations in Robotics / analyze]** A robotic manipulator consists of a chain of three links where each link's frame is transformed relative to the previous one. If we are given the individual transformation matrices $^0T_1$, $^1T_2$, and $^2T_3$ representing the relationship between successive joints, which mathematical operation correctly determines the end-effector position relative to the base frame ($^0T_3$)?
   A. The sum of the individual transformations: $^0T_1 + ^1T_2 + ^2T_3$
   B. The product of the transformations in sequential order: $^0T_1 \times ^1T_2 \times ^2T_3$ (correct)
   C. The inverse of the sum of the transformation matrices
   D. The difference between the first and last transformation matrices
   _Why:_ To find the transformation from the base frame to the end-effector (frame 3) in a multi-link chain, one must perform the composition of the individual homogeneous transforms. According to the principles of forward kinematics, this is achieved by multiplying the matrices representing each successive link: $^0T_3 = ^0T_1 \times ^1T_2 \times ^2T_3$ (Lecture-Slides (1), p.137; Lecture-Slides (1), p.138). Summing or subtracting the matrices does not represent the physical composition of coordinate frame transformations.  _Evidence:_ Lecture-Slides (1), p.136-138

**26. [Jacobians & Motion Control / apply]** A designer is implementing an open-loop motion control strategy for a mobile robot using pre-computed segments of straight lines and circles. Which of the following is a potential drawback of this specific approach?
   A. The controller will fail to adapt if the environment undergoes dynamical changes. (correct)
   B. The trajectory computation requires solving complex MIMO state feedback equations.
   C. The system cannot represent non-holonomic constraints during motion.
   D. The control law must be recalculated using a matrix K to drive error to zero.
   _Why:_ In open-loop motion control where trajectories are pre-computed (e.g., using straight lines or circles), the primary disadvantage is that the system does not adapt or correct the trajectory if dynamical changes occur in the environment (Lecture-Slides (1), p.463). The other options describe features of feedback control (driving error to zero with matrix K, Lecture-Slides (1), p.464) or general characteristics of mobile robots (non-holonomic systems, Lecture-Slides (1), p.462).  _Evidence:_ Lecture-Slides (1), p.463-465; Lecture-Slides (1), p.461-462

**27. [Jacobians & Motion Control / analyze]** When evaluating different strategies for mobile robot motion control, what is a primary reason why open-loop control using pre-computed trajectories might fail in dynamic environments?
   A. It does not possess the ability to adapt or correct the trajectory if dynamical changes occur in the environment (correct)
   B. The pre-computation of smooth segments like clothoids and circles is mathematically impossible for non-holonomic systems
   C. The controller cannot account for the velocity and acceleration constraints of the robot
   D. The control law lacks a feedback matrix K to drive the error to zero
   _Why:_ Open-loop control relies on pre-computed trajectories (such as straight lines or circular segments); however, a significant disadvantage is that it does not adapt or correct the trajectory if dynamical changes in the environment occur (Lecture-Slides (1), p.463). While limitations in velocity/acceleration are also disadvantages of open-loop control (Lecture-Slides (1), p.463), and feedback control specifically uses a matrix K to drive error to zero (Lecture-Slides (1), p.464), the lack of adaptation to environmental changes is the specific reason it fails in dynamic settings.  _Evidence:_ Lecture-Slides (1), p.463-465

**28. [Robot Navigation & Planning / understand]** In the context of motion planning, how does C-space (configuration space) simplify the process of finding a path for a robot?
   A. It allows the robot to navigate without needing to know its position through behavior-based methods.
   B. It reduces the complex problem of moving a robot to the simpler task of finding a path for a single point. (correct)
   C. It eliminates the need to discretize the state space when dealing with high-dimensional robots.
   D. It enables the use of grid-based discretization even when the dimensionality exceeds 6.
   _Why:_ The concept of C-space is used to reduce motion planning to finding a path for a single point (Lecture-Slides (1), p.324). Behavior-based navigation is an alternative approach that does not necessarily require localization (Lecture-Slides (1), p.662), but it is not how C-space simplifies the problem. Discretizing the state space is still necessary because each position in a continuous space has infinite successors (Lecture-Slides (1), p.301), and grid-based discretization specifically faces impracticality issues when the dimension of the C-space is greater than 6 due to exponential growth (Lecture-Slides (1), p.302).  _Evidence:_ Lecture-Slides (1), p.322-324; Lecture-Slides (1), p.661-665; Lecture-Slides (1), p.297-303

**29. [Sensors: Laser Range & LiDAR / remember]** Which of the following best describes a key characteristic of LiDAR (Laser Detection and Ranging) compared to ultrasonic sensors?
   A. It utilizes the propagation of acoustic waves for distance measurement.
   B. It uses electromagnetic waves and typically operates at a medium range. (correct)
   C. It is primarily used for sensing soft surfaces that absorb energy.
   D. It relies on the speed of sound to calculate the time of flight.
   _Why:_ LiDAR (Light Detection and Ranging) uses electromagnetic waves (specifically laser pulses/phase modulation) and is characterized as having a medium range (Lecture-Slides (1), p.479). In contrast, ultrasonic sensors use the propagation of sound/acoustic waves (Lecture-Slides (1), p.533) and are often used for short-range sensing or can face issues with soft surfaces that absorb sound energy (Lecture-Slides (1), p.538).  _Evidence:_ Lecture-Slides (1), p.476-479; Lecture-Slides (1), p.538-541; Lecture-Slides (1), p.531-534; Lecture-Slides (1), p.546-548

**30. [Map Representation & Topology / understand]** In a topological decomposition of an environment, what do the nodes and edges specifically represent?
   A. The metric distances and orientation between landmarks
   B. The connectivity between locations and the specific locations themselves (correct)
   C. The occupancy probabilities of a discretized grid
   D. The geometric lines that define the boundaries of polygons
   _Why:_ In topological decomposition, nodes represent locations (or entities) and edges represent connectivity (the relationship/connection between those locations) (Lecture-Slides (1), p.694). The other options describe different map representations: metric distances/orientation refer to continuous metric maps (Lecture-Slides (1), p.688); occupancy probabilities refer to occupancy grids (Lecture-Slides (1), p.693); and geometric lines defining polygons refer to exact cell decomposition (Lecture-Slides (1), p.690).  _Evidence:_ Lecture-Slides (1), p.694-697
