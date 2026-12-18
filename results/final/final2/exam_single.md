# exam_single

**1. [Camera Optics and Light Propagation / remember]** According to the models for light propagation, which model describes light as traveling in rays from light sources?
   A. Wave optics
   B. Geometric optics (correct)
   C. Quantum optics
   D. Maxwell's equations
   _Why:_ The course material states that in geometric or ray optics, light propagation is described by rays from the light sources.  _Evidence:_ none

**2. [Camera Optics and Light Propagation / apply]** If a camera uses an extremely long exposure time while the robot is moving quickly, what is the most likely visual result?
   A. The image will be darker due to less light reaching the sensor.
   B. The image will show increased motion blur. (correct)
   C. The colors will become desaturated due to pixel bleeding.
   D. The image will exhibit vignetting at the edges.
   _Why:_ Long exposure time leads to motion blur.  _Evidence:_ none

**3. [Sensor Characteristics and Demosaicing / understand]** What is the primary purpose of the demosaicing process in a single-chip camera?
   A. To separate light into red, green, and blue channels using a beam splitter.
   B. To increase the shutter speed to prevent motion blur.
   C. To interpolate missing color values to obtain RGB values for all pixels. (correct)
   D. To reduce lens errors by limiting the distance from the optical axis.
   _Why:_ Demosaicing is the process of interpolating the missing color values to obtain RGB values for all pixels.  _Evidence:_ none

**4. [Sensor Characteristics and Demosaicing / analyze]** Compare a three-chip camera to a single-chip camera. Which statement correctly identifies a functional difference?
   A. Three-chip cameras use interpolation, whereas single-chip cameras use a beam splitter.
   B. Single-chip cameras use separate filters for red, green, and blue via a beam splitter.
   C. Three-chip cameras use a beam splitter to separate light into three colors before reaching the chips. (correct)
   D. Single-chip cameras do not require demosaicing because they capture full RGB per pixel.
   _Why:_ In a three-chip camera, light is separated with a beam splitter into red, green, and blue components for separate chips.  _Evidence:_ none

**5. [Lens Aberrations and Artifacts / remember]** Which phenomenon is defined as the combination of spherical aberration and astigmatism when rays strike the lens at an angle to the optical axis?
   A. Vignetting
   B. Comatic aberration (correct)
   C. Rolling shutter
   D. Demosaimng
   _Why:_ Comatic aberration (coma) is the combination of spherical aberration and astigmatism when incoming rays strike the lens at an angle to the optical axis.  _Evidence:_ none

**6. [Lens Aberrations and Artifacts / apply]** A photographer wants to minimize the error caused by a lens where the error increases with distance from the optical axis. Which adjustment should they make?
   A. Increase the aperture size.
   B. Decrease the aperture size. (correct)
   C. Increase the exposure time.
   D. Use a faster shutter speed.
   _Why:_ The aperture limits the maximum distance from the optical axis where lens errors increase; therefore, reducing the aperture (smaller pinhole) reduces these errors.  _Evidence:_ none

**7. [Homogeneous Coordinates and Projective Geometry / understand]** In homogeneous coordinates, how is an n-dimensional Euclidean point represented?
   A. Using an n-dimensional vector with the last element set to 0.
   B. Using an n+1 dimensional vector where the (n+1)th dimension is set to 1. (correct)
   C. Using an n-1 dimensional vector to represent projection.
   D. Using a vector where all dimensions are scaled by the distance to the origin.
   _Why:_ Homogeneous coordinates use an n+1 dimensional vector to represent the n-dimensional Euclidean point, setting the (n+1)th dimension to 1.  _Evidence:_ none

**8. [Homogeneous Coordinates and Projective Geometry / apply]** Given a 2D Euclidean point $(x, y)$, what is its corresponding representation in homogeneous coordinates?
   A. $(x, y, 0)$
   B. $(1, x, y)$
   C. $(x, y, 1)$ (correct)
   D. $(x/y, 1, 1)$
   _Why:_ To represent a Euclidean point in H.C., you set the $n+1$ dimension to the value 1.  _Evidence:_ none

**9. [Vanishing Points and Infinity in Projection / remember]** In the context of homogeneous coordinates, what is true about all lines that pass through the point at infinity $(0, 0, 1)^T$?
   A. They are all perpendicular to each other.
   B. They are all parallel to each other. (correct)
   C. They all intersect at the origin.
   D. They represent the horizon line of the camera.
   _Why:_ All lines that pass through a specific point at infinity are parallel to each other.  _Evidence:_ none

**10. [Vanishing Points and Infinity in Projection / understand]** What does it mean for two lines to meet at a point at infinity in a projective geometry context?
   A. The lines are intersecting at the camera origin.
   B. The lines are perpendicular to the optical axis.
   C. The lines are parallel to each and meet at a point with $w=0$. (correct)
   D. The lines have become 3D objects.
   _Why:_ All parallel lines meet at one point at infinity (where the homogeneous coordinate $w$ is zero).  _Evidence:_ none

**11. [2D/3D Transformations and Matrices / apply]** If you are performing a projective transformation using a matrix $H$, what property must this matrix possess?
   A. It must be a rotation matrix.
   B. It must be an invertible linear mapping of homogeneous vectors. (correct)
   C. It must be a diagonal matrix representing scale only.
   D. It must have a determinant of zero.
   _Why:_ A projective transformation is an invertible linear mapping of homogeneous vectors to homogeneous vectors via a matrix.  _Evidence:_ none

**12. [2D/3D Transformations and Matrices / analyze]** When examining a hierarchical taxonomy of 2D transformations, how does a rotation differ from a translation in terms of its effect on the coordinate system?
   A. Rotation is a non-linear transformation, while translation is linear.
   B. Translation changes the origin, whereas rotation changes the orientation/axes direction. (correct)
   C. Rotation preserves length but translation does not.
   D. Both are types of projective transformations that do not preserve straight lines.
   _Why:_ In the context of geometric transformations, translations move the origin, while rotations change the axes' directions (orientation).  _Evidence:_ none

**13. [Camera Calibration: Intrinsics and Extrinsics / understand]** In the camera mapping process, which parameter set describes the transformation from the world coordinate system to the camera coordinate system?
   A. Intrinsic parameters
   B. Extrinsic parameters (correct)
   C. Demosaicing parameters
   D. Albedo parameters
   _Why:_ Extrinsics represent the transformation from the world coordinate system to the camera coordinate system.  _Evidence:_ none

**14. [Camera Calibration: Intrinsics and Extrinsics / apply]** A technician is setting up a camera. They have defined the rotation and translation that moves the world origin to the camera center. Which part of the calibration matrix have they completed?
   A. Intrinsic parameters
   B. Extrinsic parameters (correct)
   C. The focal length calculation
   D. The principal point adjustment
   _Why:_ Defining the transformation from world coordinates to the camera center (origin of the camera c.s.) is the definition of extrinsic parameters.  _Evidence:_ none

**15. [Camera Calibration: Intrinsics and Extrinsics / analyze]** If a calibration matrix includes scale differences ($m$) in $x$ and $y$, which type of camera model is being described?
   A. An ideal pinhole camera.
   B. A camera with only rotation and translation (extrinsic).
   C. An affine camera including scale and potentially shear. (correct)
   D. A purely non-linear camera model.
   _Why:_ The inclusion of scale differences ($m$) in $x$ and $y$, along with possible shear compensation, refers to an affine camera model.  _Evidence:_ none

**16. [Pinhole Model and Projection Mapping / remember]** Which of the following is a property of the Pinhole Camera Model?
   A. It is length-preserving.
   B. It is not length-preserving (size is inversely proportional to distance). (correct)
   C. It maps straight lines to curves.
   D. It preserves the area of objects.
   _Why:_ The pinhole camera is not length-preserving; the size of objects is inversely proportional to the distance.  _Evidence:_ none

**17. [Pinhole Model and Projection Mapping / apply]** If a point in the camera coordinate system has coordinates $(0, 0, c)$ where $c < 0$, what does this represent in the context of the image plane?
   A. The point is at the center of the sensor.
   B. The point is on the image plane behind the camera origin. (correct)
   C. The point is at infinity.
   D. The point is part of the extrinsic transformation.
   _Why:_ In the provided example, $(0, 0, c)$ with $c < 0$ represents a point on the image plane relative to the camera origin.  _Evidence:_ none

**18. [Robotic Kinematics and DH Parameters / understand]** What does 'Forward Kinematics' calculate in a robotic system?
   A. The joint velocities required for a specific end-effector velocity.
   B. The mapping from joint parameters to the end-effector position/orientation. (correct)
   C. The forces required at each link to move the robot.
   D. The path planning from an initial point to a goal point.
   _Why:_ Forward Kinematics refers to the process of calculating the pose of the end-effector based on the joint parameters (link transformations).  _Evidence:_ none

**19. [Robotic Kinematics and DH Parameters / apply]** In a robotic chain where $T_i$ represents the transformation of link $i$, how is the total transformation from link 0 to link $N$ calculated?
   A. $T = T_0 + T_1 + ... + T_n$
   B. $T = T_0 \times T_1 \times ... \times T_{N-1}$ (correct)
   C. $T = T_N / T_0$
   D. $T = \text{det}(T_0 ... T_N)$
   _Why:_ The total transformation is obtained by the product of the individual link transformations: $T = T_0 T_1 ... T_{N-1}$.  _Evidence:_ none

**20. [Robotic Kinematics and DH Parameters / analyze]** A robot reaches a 'Kinematic Singularity'. What is the physical consequence of this state?
   A. The robot gains extra degrees of freedom.
   B. The robot's end-effector loses the ability to move in or rotate about certain directions. (correct)
   C. The robot's movement becomes perfectly linear.
   D. The joint velocities become zero and cannot be increased.
   _Why:_ At a kinematic singularity, the effector loses the ability to move in a direction or to rotate about a direction (the determinant of the Jacobian is 0).  _Evidence:_ none

**21. [Jacobians and Differential Motion / apply]** If you are calculating the relationship between joint velocities and the resulting linear/angular velocity of the end-effector, which mathematical tool are you using?
   A. The Pinhole Model
   B. The Jacobian matrix (correct)
   C. The DLT algorithm
   D. The DH Parameters
   _Why:_ The Jacobian relates joint velocities to the linear and angular velocities of the robot's end-effector.  _Evidence:_ none

**22. [Jacobians and Differential Motion / analyze]** What happens to the determinant of the Jacobian matrix ($J$) as a robot approaches a singularity?
   A. It approaches infinity.
   B. It approaches zero. (correct)
   C. It remains constant regardless of configuration.
   D. It becomes equal to the scale factor $m$.
   _Why:_ A kinematic singularity is characterized by $\text{det}(J) = 0$, meaning as it approaches singularity, the determinant approaches zero.  _Evidence:_ none

**23. [Robot Motion Planning and Control / understand]** In Probabilistic Roadmap (PRM) planning, why is the method considered effective?
   A. It guarantees the shortest possible path.
   B. Because most feasible spaces verify good geometric visibility properties where every configuration 'sees' a fraction of the space. (correct)
   C. It uses only topological decomposition to find nodes.
   D. It avoids all kinematic singularities by design.
   _Why:_ PRM works because most feasible spaces have good geometric (visibility) properties, allowing configurations to see a significant fraction of the space.  _Evidence:_ none

**24. [Robot Motion Planning and Control / apply]** When planning a path for a robot, if an intermediate point $C$ is found to be 'unreachable', what does this imply about the Cartesian planning?
   A. The start and goal points are also unreachable.
   B. The path is valid but inefficient.
   C. There are difficulties in the Cartesian planning due to obstacles or constraints. (correct)
   D. The robot has reached a singularity.
   _Why:_ Even if initial and goal points are reachable, intermediate points may be unreachable, presenting difficulties in Cartesian planning.  _Evidence:_ none

**25. [Sensors: Laser Range and LiDAR / remember]** Which of the following is an example of a robot used for planet exploration as shown in the course material?
   A. Castor Wheel robot
   B. Europa Robot (correct)
   C. Pinhole Camera
   D. Demosaicing sensor
   _Why:_ The 'Europa Robot' is specifically mentioned in the context of obstacle and terrain detection/planet exploration.  _Evidence:_ none

**26. [Sensors: Laser Range and LiDAR / understand]** What is a primary challenge when a robot approaches a singularity during motion?
   A. Loss of sensor resolution.
   B. Some joint velocities may cause deviations or difficulties in control. (correct)
   C. The camera will experience rolling shutter effects.
   D. The albedo of the terrain becomes impossible to measure.
   _Why:_ Approaching singularities can cause certain joint velocities to lead to deviations or control difficulties.  _Evidence:_ none

**27. [Map Representation and Topological Decomposition / understand]** In a topological decomposition of a map, what do 'nodes' and 'edges' represent?
   A. Nodes are pixels; edges are boundaries.
   B. Nodes represent locations; edges represent connectivity. (correct)
   C. Nodes represent sensors; edges represent data streams.
   D. Nodes represent rotation; edges represent translation.
   _Why:_ In topological decomposition, nodes represent locations and edges represent connectivity.  _Evidence:_ none

**28. [Map Representation and Topological Decomposition / analyze]** How does the use of SIFT features relate to automatic map building in a topological context?
   A. SIFT is used to calculate the Jacobian.
   B. SIFT features are used to identify landmarks for constructing the topological map. (correct)
   C. SIFT helps in calculating the intrinsic camera parameters.
   D. SIFT is only used for demosaicing single-chip cameras.
   _Why:_ The course material indicates that SIFT features can be used in the automatic building of topological maps.  _Evidence:_ none

**29. [Feature Extraction and Object Recognition / remember]** Which algorithm is specifically mentioned for line extraction from 2D range data?
   A. RANSAC (correct)
   B. Demosaicing
   C. DH Parameters
   D. Cramer's Rule
   _Why:_ Algorithm 4: RANSAC is described as being used for line extraction from 2D range data.  _Evidence:_ none

**30. [Feature Extraction and Object Recognition / apply]** If you are trying to extract lines from a set of 2D points using an iterative method that seeks to find the best model, which algorithm would you implement?
   A. Bilinear interpolation
   B. RANSAC (correct)
   C. Forward Kinematics
   D. The Pinhole Model
   _Why:_ RANSAC is used for tasks like line extraction from 2D range data.  _Evidence:_ none
