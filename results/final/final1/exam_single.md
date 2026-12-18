# exam_single

**1. [Camera Sensor & Light Properties / remember]** What does a camera measure for each pixel?
   A. Color temperature
   B. Light intensity (correct)
   C. Depth information
   D. Pixel frequency
   _Why:_ According to the course material, cameras measure the light intensity for each pixel.  _Evidence:_ none

**2. [Image Formation & Artifacts / understand]** What is a likely consequence of using a very long exposure time in a camera?
   A. Increased sharpness
   B. Motion blur (correct)
   C. Reduced brightness
   D. Loss of color information
   _Why:_ The material states that a long exposure time leads to motion blur.  _Evidence:_ none

**3. [Image Formation & Artifacts / apply]** In a single-chip camera, how are the final RGB values for a pixel obtained from the raw sensor data?
   A. By using three separate filters and a beam splitter
   B. Through demosaicing via interpolation of missing color values (correct)
   C. By increasing the shutter speed during capture
   D. By applying geometric ray optics to each photon
   _Why:_ Single-chip cameras require demosaicing, which is the process of interpolating missing color values to obtain RGB values.  _Evidence:_ none

**4. [Pinhole Camera Model & Optics / remember]** Which property describes how a pinhole camera affects straight lines?
   A. It is length-preserving
   B. It is line-preserving (correct)
   C. It is scale-preserving
   D. It is rotation-preserving
   _Why:_ The pinhole camera model is described as being line-preserving (straight lines are mapped to straight lines).  _Evidence:_ none

**5. [Pinhole Camera Model & Optics / analyze]** How does the aperture size affect the quality of an image in terms of lens errors?
   A. A larger aperture increases the distance from the optical axis, increasing error
   B. A smaller aperture increases the maximum distance from the optical axis
   C. The aperture limits the maximum distance from the optical axis to reduce lens error (correct)
   D. The aperture has no effect on spherical aberration or lens error
   _Why:_ The material states that the error of a lens increases with the distance from the optical axis and the aperture limits this maximum distance.  _Evidence:_ none

**6. [Light Propagation Models / remember]** Which model describes light propagation using rays from light sources?
   A. Wave optics
   B. Particle/quantum optics
   C. Geometric or ray optics (correct)
   D. Maxwell's equations
   _Why:_ In geometric optics, light propagation is described by rays from the light sources.  _Evidence:_ none

**7. [Homogeneous Coordinates Conversion / apply]** If a 2D Euclidean point is represented as (x, y), how would it be represented in Homogeneous Coordinates (H.C.) with the last coordinate set to 1?
   A. (x, y)
   B. (x, y, 0)
   C. (x, y, 1) (correct)
   D. (1, x, y)
   _Why:_ To represent an n-dimensional Euclidean point in H.C., you set the (n+1)-th dimension to 1.  _Evidence:_ none

**8. [Homogeneous Coordinates Conversion / analyze]** Given a homogeneous vector [x, y, w], what is the corresponding Euclidean coordinate in the 2D plane?
   A. (x, y)
   B. (x/w, y/w) (correct)
   C. (x*w, y*w)
   D. (x+w, y+w)
   _Why:_ The conversion from homogeneous to Euclidean coordinates involves dividing by the weight component (w).  _Evidence:_ none

**9. [Projective Geometry & Vanishing Points / understand]** What is a characteristic property of the pinhole camera model regarding object size?
   A. It is length-preserving
   B. Size is inversely proportional to distance (correct)
   C. Objects at infinity appear larger
   D. It preserves the absolute scale of objects
   _Why:_ The pinhole camera model is not length-preserving; the size of objects is inversely proportional to the distance.  _Evidence:_ none

**10. [Projective Geometry & Vanishing Points / apply]** If multiple lines in a 3D scene are parallel to each other, where do they meet in the projective plane?
   A. At the origin of the camera coordinate system
   B. At a point at infinity (correct)
   C. They never meet even in H.C.
   D. At the principal point
   _Why:_ All parallel lines meet at one point at infinity in the context of homogeneous coordinates.  _Evidence:_ none

**11. [2D Transformations & Line Equations / apply]** How can a line equation in a 2D plane be expressed using a dot product?
   A. Using only the intercept method
   B. As a standard Hesse form (correct)
   C. By the product of two points
   D. Through the scale and shear parameters
   _Why:_ The material states that a line equation can be expressed by the Dot Product, standard Hesse, intercept, or point forms.  _Evidence:_ none

**12. [2D Transformations & Line Equations / analyze]** In the context of 2D transformations, what is the effect of 'shear' on a geometric shape?
   A. It changes the scale of the object uniformly
   B. It compensates for digital camera sensor alignment
   C. It distorts the shape by shifting points proportional to their distance from an axis (correct)
   D. It rotates the object around the origin
   _Why:_ Shear compensation is mentioned in the context of calibration matrices, implying shear is a transformation that affects coordinates based on position.  _Evidence:_ none

**13. [Points and Lines at Infinity / understand]** What does it mean for a line to pass through the point at infinity [0, 0, 1] in H.C.?
   A. The line is vertical
   B. The line passes through the camera origin
   C. The line is parallel to the y-axis (correct)
   D. The line has no slope
   _Why:_ A line passing through a point at infinity corresponds to lines in a specific direction (e.g., parallel to an axis).  _Evidence:_ none

**14. [Camera Extrinsics & Intrinsics / remember]** Which parameter set describes the transformation from the world coordinate system to the camera coordinate system?
   A. Intrinsic parameters
   B. Extrinsic parameters (correct)
   C. Calibration matrix
   D. Aperture settings
   _Why:_ Extrinsics represent the mapping from world coordinates to the camera coordinate system.  _Evidence:_ none

**15. [Camera Extrinsics & Intrinsics / apply]** If you are given a point in the camera coordinate system and need to find its location in the world coordinate system, which parameters must be used?
   A. Intrinsic parameters only
   B. Extrinsic parameters only
   C. Both Intrinsic and Extrinsic parameters (correct)
   D. Only the focal length
   _Why:_ To map between world and sensor/pixel coordinates, one needs both extrinsic (world to camera) and intrinsic (camera to sensor) parameters.  _Evidence:_ none

**16. [Camera Calibration & Mapping / understand]** What is the purpose of the calibration matrix in an ideal camera model?
   A. To adjust the exposure time
   B. To map a 3D point to the image plane (correct)
   C. To define the rotation of the robot arm
   D. To calculate the light intensity of pixels
   _Why:_ The calibration matrix is defined to handle the projection that maps a point to the image plane.  _Evidence:_ none

**17. [Camera Calibration & Mapping / apply]** In a camera calibration matrix, what does the parameter 's' typically represent in modern digital cameras?
   A. Scale difference between x and y
   B. Shear compensation (correct)
   C. The focal length
   D. The principal point offset
   _Why:_ The material notes that for digital cameras, we typically assume shear s ≈ 0.  _Evidence:_ none

**18. [Robotic Kinematics & DH Parameters / apply]** Using the provided link formula structure, how is the transformation of Link i calculated?
   A. By adding all previous transformations
   B. By multiplying the sequence of transformations from 0 to i-1 (correct)
   C. By subtracting the origin of the world frame
   D. By calculating the Jacobian determinant
   _Why:_ The material shows $T^i = T^{i-1} \times ... \times T^0$, representing a chain of transformations.  _Evidence:_ none

**19. [Robotic Kinematics & DH Parameters / analyze]** What occurs when the determinant of the Jacobian matrix becomes zero?
   A. The robot reaches its goal point
   B. A kinematic singularity is reached (correct)
   C. The robot moves with maximum velocity
   D. The transformation becomes an identity matrix
   _Why:_ A kinematic singularity occurs when the determinant of the Jacobian is 0, causing the effector to lose the ability to move in certain directions.  _Evidence:_ none

**20. [Homogeneous Transformations in Robotics / apply]** If a transformation matrix $T$ represents the movement from Frame A to Frame C, and another matrix $T'$ represents the movement from Frame C to Frame B, how is the transformation from A to B found?
   A. $T + T'$
   B. $T \times T'$ (correct)
   C. $T / T'$
   D. $T^{-1} \times T'$
   _Why:_ In robotics/homogeneous transformations, sequential frames are combined via matrix multiplication.  _Evidence:_ none

**21. [Homogeneous Transformations in Robotics / analyze]** How does the presence of a singularity affect the motion of a robot near that point?
   A. The robot moves faster than intended
   B. Joint velocities may cause deviations or become unmanageable (correct)
   C. The robot's path becomes perfectly straight
   D. The transformation matrix becomes non-invertible but easy to solve
   _Why:_ Approaching singularities can cause joint velocities to lead to deviations in the desired path.  _Evidence:_ none

**22. [Jacobian Matrices & Differential Motion / apply]** What two types of velocities are associated with a rotating object in the context of kinematics?
   A. Radial and Tangential
   B. Linear and Angular (correct)
   C. Horizontal and Vertical
   D. Constant and Variable
   _Why:_ The material specifically mentions 'Linear & Angular Velocities' as quantities associated with a rotating object.  _Evidence:_ none

**23. [Jacobian Matrices & Differential Motion / analyze]** If the Jacobian matrix $J$ relates joint velocities to end-effector velocities, what does $\text{det}(J) = 0$ imply?
   A. The robot is at its target position
   B. The robot is in a singular configuration (correct)
   C. The robot is moving at constant speed
   D. The mapping is perfectly linear
   _Why:_ When the determinant of the Jacobian is zero, the robot is in a kinematic singularity.  _Evidence:_ none

**24. [Robot Control & Navigation / understand]** What is a potential difficulty in Cartesian planning for robots?
   A. The robot moves too slowly
   B. Intermediate points (C) might be unreachable (correct)
   C. The sensors provide too much data
   D. The transformation matrices are too large
   _Why:_ The material notes that in Cartesian planning, difficulties arise if intermediate points are unreachable.  _Evidence:_ none

**25. [Robot Control & Navigation / apply]** Why does the Probabilistic Roadmap (PRM) algorithm work effectively for many feasible spaces?
   A. It uses only a single fixed path
   B. Every configuration 'sees' a significant fraction of the feasible space (correct)
   C. It avoids all singularities automatically
   D. It relies on the determinant of the Jacobian
   _Why:_ PRM works because most feasible spaces have good visibility properties where every configuration sees much of the space.  _Evidence:_ none

**26. [Sensors (Laser/Lidar) / remember]** In the context of robot perception, which sensor data is compared alongside camera video?
   A. Acoustic sensors
   B. Thermal imaging
   C. Visual Data Panels (e.g., different perspectives) (correct)
   D. Pressure sensors
   _Why:_ The course material shows a comparison of sensor data including 'Camera Panel' and other visual perspectives.  _Evidence:_ none

**27. [Map Representation & Topology / understand]** In a topological decomposition of a map, what do the 'nodes' and 'edges' represent?
   A. Pixels and colors
   B. Location and connectivity (correct)
   C. Distance and speed
   D. Light intensity and frequency
   _Why:_ Topological decomposition uses nodes to represent location and edges to represent connectivity.  _Evidence:_ none

**28. [Map Representation & Topology / analyze]** How can a topological map be automatically built using vision?
   A. By calculating the Jacobian
   B. By using SIFT features (correct)
   C. By measuring photon energy
   D. By adjusting the aperture size
   _Why:_ The material mentions that automatic map building of a topological map can use SIFT features.  _Evidence:_ none

**29. [Feature Extraction & Recognition / understand]** What is the purpose of the RANSAC algorithm as described in the lecture slides?
   A. To calculate the rotation matrix
   B. For line extraction from 2D range data (correct)
   C. To interpolate missing color values
   D. To determine the focal length
   _Why:_ RANSAC is used for line extraction from 2D range data according to the provided algorithm description.  _Evidence:_ none

**30. [Feature Extraction & Recognition / apply]** In the context of image processing, what process is used to fill in missing color values?
   A. Vignetting
   B. Demosaicing via interpolation (correct)
   C. Calibration
   D. Projective transformation
   _Why:_ Demosaicing is the process of interpolating the missing color values to obtain RGB values for all pixels.  _Evidence:_ none
