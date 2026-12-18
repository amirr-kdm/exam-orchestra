# exam_single

**1. [Demosaicing and Bayer Filter Interpolation / understand]** What is the primary purpose of demosaicing in single-chip cameras?
   A. It compresses the image data to reduce storage space by removing redundant information.
   B. It involves interpolating missing color values from a single-chip sensor to create full RGB data for every pixel. (correct)
   C. It separates light into red, green, and blue channels using a beam splitter before it hits the sensor.
   D. It adjusts the shutter speed to prevent motion blur in images with low light.
   _Why:_ The material states that demosaicing is the process of interpolating the missing color values to obtain RGB values for all pixels, typically using methods like bilinear interpolation.  _Evidence:_ none

**2. [Demosaicing and Bayer Filter Interpolation / understand]** In a single-chip camera system, what does the term 'demosaicing' describe?
   A. The interpolation of missing color values to reconstruct full-color information across the image array. (correct)
   B. The physical separation of light into three distinct beams using optical splitters.
   C. The adjustment of exposure time to balance brightness and motion blur.
   D. The correction of geometric distortions caused by lens curvature.
   _Why:_ According to the material, demosaicing specifically refers to interpolating missing color values to obtain RGB values for all pixels, which is necessary because single-chip cameras capture only one color per pixel location via a filter.  _Evidence:_ none

**3. [Rolling Shutter Distortion Effects / apply]** If a camera with a rolling shutter captures an image of a rapidly rotating helicopter propeller, what visual artifact is most likely to occur?
   A. The image will be uniformly brighter due to increased light accumulation over time.
   B. The entire image will be shifted horizontally by a fixed pixel amount for all rows simultaneously.
   C. The colors will shift towards the blue spectrum as the sensor reads out from top to bottom.
   D. A fast-rotating propeller will appear skewed or twisted because different rows are exposed at slightly different times. (correct)
   _Why:_ Rolling shutter captures images line-by-line rather than all at once. Therefore, if a fast-moving object (like a propeller) moves during the capture sequence, different parts of the object are captured at different times, resulting in skew or distortion.  _Evidence:_ none

**4. [Models for Light Propagation (Ray, Wave, Quantum) / remember]** Which three models are used to describe light propagation in physics according to the course material?
   A. Geometric optics, thermal optics, and quantum optics
   B. Ray optics, diffraction optics, and absorption optics
   C. Geometric (ray) optics, wave optics, and particle (quantum) optics (correct)
   D. Linear optics, non-linear optics, and stochastic optics
   _Why:_ The material lists the three models for light propagation as: geometric or ray optics, wave optics based on Maxwell’s equations, and particle/quantum optics.  _Evidence:_ none

**5. [Pinhole Camera Model and Similarity Triangles / understand]** Which property correctly describes the mapping behavior of an ideal pinhole camera model?
   A. It preserves both the length and angle of objects, creating a true-scale map of the scene.
   B. It maps straight lines to straight lines, but object sizes are inverse proportional to their distance from the camera. (correct)
   C. It requires complex lens elements to correct for spherical aberration and astigmatism.
   D. It produces images where all parallel lines converge at a single point on the optical axis.
   _Why:_ The pinhole camera model is line-preserving but not length-preserving; the size of objects in the image is inversely proportional to their distance from the camera.  _Evidence:_ none

**6. [Aperture Size and Depth of Field Relationship / apply]** A photographer wants to capture a landscape where both a flower in the immediate foreground and mountains in the distance are in focus. How should they adjust the aperture?
   A. Decrease the aperture size to reduce the amount of light entering the lens significantly.
   B. Increase the exposure time to allow more photons to reach the sensor and brighten the background.
   C. Use a smaller aperture (larger f-number) to increase the depth of field, keeping both foreground and background objects sharp. (correct)
   D. Move the camera closer to the subject to compensate for the reduced light gathering ability.
   _Why:_ The material states that aperture controls depth-of-field. A smaller aperture (larger f-number) increases the depth of field, allowing more of the scene to be in focus.  _Evidence:_ none

**7. [Optical Aberrations (Coma, Vignetting) / analyze]** Analyze the relationship between comatic aberration and other lens defects. How does it differ from vignetting?
   A. Vignetting occurs due to chromatic dispersion, while coma is caused strictly by manufacturing defects in the glass.
   B. Coma arises from the combination of spherical aberration and astigmatism when rays strike the lens at an angle, whereas vignetting refers to reduced brightness towards edges. (correct)
   C. Both coma and vignetting are linear errors that can be completely corrected using Direct Linear Transformation (DLT).
   D. Coma is a quantum optics effect caused by photon interference, while vignetting is a geometric shading phenomenon.
   _Why:_ Comatic aberration (coma) is described as a combination of spherical aberration and astigmatism occurring specifically when incoming rays strike the lens at an angle to the optical axis. Vignetting is separate, relating to brightness falloff.  _Evidence:_ none

**8. [Infrared Reflectivity and Hyperspectral Imaging / remember]** Which three spectral bands does the course state are mainly used in standard camera imaging?
   A. Red, Green, and Blue (RGB) (correct)
   B. Infrared, Ultraviolet, and Visible
   C. X-ray, Gamma, and Radio
   D. Visible, Thermal, and Microwave
   _Why:_ The material notes that we are mainly using three bands: red, green, and blue. While it mentions frequency depends on wavelength and refraction index, the primary visible bands listed for camera usage are RGB.  _Evidence:_ none

**9. [Albedo and Lighting Reflectivity Properties / understand]** In the context of lighting and reflectivity, what does 'albedo' refer to?
   A. The total amount of energy emitted by the sun regardless of surface interaction.
   B. The speed at which light travels through the atmosphere to reach the camera sensor.
   C. The specific wavelength of light that is absorbed most efficiently by pigment molecules.
   D. A measure of how much light a material reflects, influencing the final brightness in the image. (correct)
   _Why:_ Albedo is defined as a measure of the reflection properties of a material. Light intensity in an image depends on the light source, these reflection properties (albedo), and relative locations.  _Evidence:_ none

**10. [Vanishing Points in Projective Geometry / apply]** In projective geometry using homogeneous coordinates, how are two parallel lines in the original Euclidean plane represented after transformation?
   A. They remain non-intersecting, requiring an infinite amount of memory to store their paths.
   B. They converge at the principal point of the camera image plane.
   C. They meet at a specific 'point at infinity' defined by homogeneous coordinates where the last component is zero. (correct)
   D. They become perpendicular lines in the transformed Euclidean space.
   _Why:_ Homogeneous coordinates allow parallel lines (which have no intersection in Euclidean geometry) to be represented as intersecting at a point at infinity. This is key for projective transformations.  _Evidence:_ none

**11. [Conversion Between Homogeneous and Euclidean Coordinates / remember]** How do you generally convert a point from homogeneous coordinates to Euclidean coordinates?
   A. Add 1 to each of the first two coordinates and discard the third.
   B. Divide the first n components by the (n+1)-th component (the weight). (correct)
   C. Multiply all components by the determinant of the transformation matrix.
   D. Take the square root of the sum of squares of all components.
   _Why:_ To convert from homogeneous coordinates (x, y, w) to Euclidean coordinates (X, Y), one divides the components by the last component: X = x/w and Y = y/w. The material mentions dropping the third coordinate in some contexts but the general conversion involves division or normalization.  _Evidence:_ none

**12. [Fundamental Theorem of Projective Geometry / analyze]** What does the Fundamental Theorem of Projective Geometry imply about determining a transformation?
   A. Every projective transformation is uniquely defined by the images of four non-collinear points (a quadrangle). (correct)
   B. Projective transformations preserve distances and angles, unlike affine transformations.
   C. Only rotations and translations are considered projective transformations in 2D space.
   D. A projective transformation cannot be inverted unless it is an identity matrix.
   _Why:_ The Fundamental Theorem of Projective Geometry states that every projective transformation is determined by the images of four points in general position. This allows mapping between planes.  _Evidence:_ none

**13. [2D Transformation Hierarchies (Affine vs Projective) / apply]** How do 2D affine transformations relate to general projective transformations in terms of hierarchy?
   A. Affine transformations can represent perspective projections, while projective transformations cannot.
   B. Projective transformations require fewer parameters than affine transformations for 2D mapping.
   C. The two hierarchies are identical; any affine transformation is also a projective one with the same matrix structure.
   D. Affine transformations preserve parallel lines and are a special case of projective transformations where the last row of the homogeneous matrix is constrained. (correct)
   _Why:_ Affine transformations are a subset of projective transformations. Affine transforms preserve parallel lines and use a specific form of homogeneous matrix where the last row is [0 0 1]. Projective transforms are more general.  _Evidence:_ none

**14. [Line Equations in Homogeneous Coordinates / understand]** In homogeneous coordinates, what condition must be met for a point to lie on a given line?
   A. The cross product of the line vector and the point vector equals zero.
   B. The dot product of the homogeneous line vector and the homogeneous point vector equals zero. (correct)
   C. The determinant of the matrix formed by the line and point vectors is non-zero.
   D. The Euclidean distance between the line coefficients and the point coordinates is minimized.
   _Why:_ A homogeneous line is a 3-dimensional vector. A point lies on the line if their dot product is zero.  _Evidence:_ none

**15. [Intersection of Lines using Cramer's Rule and Cross Product / apply]** What is the most efficient method described in the material for computing the intersection of two lines using homogeneous coordinates?
   A. Calculate the dot product of the two line vectors and divide by the cosine of the angle between them.
   B. Solve a system of linear equations using substitution methods on the Euclidean coordinates.
   C. Compute the cross product of the two homogeneous line vectors to yield the intersection point. (correct)
   D. Average the coefficients of the two lines component-wise.
   _Why:_ The material states that the intersection of two lines in H.C. is given by the cross product of their homogeneous line vectors.  _Evidence:_ none

**16. [Points and Lines at Infinity (Ideal Line) / remember]** In homogeneous geometry, how is the 'line at infinity' defined?
   A. It is defined by the set of points where the last homogeneous component (w) is zero. (correct)
   B. It corresponds to the x-axis in the standard Euclidean plane.
   C. It is located at the origin (0,0) of the camera coordinate system.
   D. It represents all possible vanishing points for orthogonal axes only.
   _Why:_ The ideal line (line at infinity) consists of all points where the homogeneous coordinate w is zero. All parallel lines meet at a point on this line.  _Evidence:_ none

**17. [3D Homogeneous Coordinates and Points at Infinity / understand]** How are 3D points at infinity represented in homogeneous coordinates?
   A. They are identical to Euclidean coordinates but with an added timestamp for motion tracking.
   B. A 3D point at infinity is represented by a 4-dimensional homogeneous vector where the fourth component (w) is zero. (correct)
   C. They require a separate coordinate system distinct from standard homogeneous 4D vectors.
   D. The last component must be set to 1 to normalize the vector for distance calculations.
   _Why:_ 3D points are represented by a 4-dimensional vector. Points at infinity have the last component set to zero.  _Evidence:_ none

**18. [Decomposition of Camera Mapping into Extrinsics and Intrinsics / analyze]** Analyze the structure of the full camera mapping from world coordinates to pixel coordinates. How is it typically decomposed?
   A. Extrinsics describe the internal lens properties, while intrinsics define the camera's position in the world.
   B. The mapping is a single monolithic matrix that cannot be factored without losing information about lens distortion.
   C. The overall projection can be decomposed into extrinsic parameters (pose) and intrinsic parameters (optical characteristics), allowing separate calibration of position and optics. (correct)
   D. Intrinsics depend on the world coordinate system, while extrinsics are fixed properties of the camera hardware.
   _Why:_ The mapping from world to pixel is decomposed into extrinsics (world-to-camera rigid transformation) and intrinsics (camera-to-sensor projection). This decomposition allows for modular calibration.  _Evidence:_ none

**19. [Collinearity Equations in Euclidean Coordinates / apply]** What do the collinearity equations represent in camera geometry?
   A. An equation relating the 2D image pixel coordinates to the 3D world coordinates via the camera's intrinsic and extrinsic matrices. (correct)
   B. A formula calculating the Euclidean distance between two points on the image plane.
   C. A method for determining the focal length solely from the size of the sensor chip.
   D. An algorithm for detecting straight lines in a 2D image using Hough transforms.
   _Why:_ The collinearity equation relates image coordinates (u,v) to world coordinates (X,Y,Z) using intrinsic and extrinsic parameters. It is the fundamental equation for camera projection in Euclidean terms.  _Evidence:_ none

**20. [Non-Linear Lens Distortion Corrections / remember]** What is true about non-linear lens distortion corrections in the camera model?
   A. They are handled exclusively by increasing the image resolution to 4K or higher.
   B. They involve only rotation matrices applied after the perspective division.
   C. They can be fully corrected using Direct Linear Transformation (DLT) without additional parameters.
   D. They include effects like barrel and pincushion distortion, which are non-linear mappings applied after the ideal projection. (correct)
   _Why:_ The material mentions non-linear errors (like lens distortion) after considering linear errors. These are often modeled separately from the main affine projection.  _Evidence:_ none

**21. [Inversion of Camera Mapping (Image to World) / analyze]** Analyze the process of recovering 3D world coordinates from a single 2D image pixel. What is the fundamental challenge?
   A. It is a simple linear operation that can be performed by inverting the calibration matrix directly.
   B. It is an ill-posed problem because multiple 3D points along a ray project to the same 2D pixel, requiring additional constraints or sensors for depth recovery. (correct)
   C. It requires knowing the exact color of every object in the scene to reconstruct its geometry.
   D. It can only be solved if the camera has infinite focal length.
   _Why:_ The mapping from image to world is not unique (inverse problem) because depth information is lost during projection. The material asks 'What to do if we want to get information about...' implying the difficulty of inversion.  _Evidence:_ none

**22. [Homogeneous Transform Composition (APBORG Rule) / understand]** What is the principle behind composing homogeneous transformations for a robotic arm or coordinate chain?
   A. Transformations are composed by multiplying matrices in the sequence corresponding to the path through intermediate coordinate frames (e.g., Base to Joint 1, Joint 1 to End Effector). (correct)
   B. All transformation matrices must be added together element-wise to form a single combined matrix.
   C. The order of multiplication does not matter because rotation matrices are always commutative.
   D. Only the translation components need to be composed; rotations are applied independently at the final step.
   _Why:_ The APBORG rule (or similar composition rules) dictates that when transforming between frames, you multiply matrices in the order of the path from the base frame to the target frame. The material shows homogeneous transforms between frames A and C.  _Evidence:_ none

**23. [Denavit-Hartenberg Parameters for Robot Kinematics / apply]** In forward kinematics, what is the purpose of Denavit-Hartenberg (DH) parameters?
   A. They describe the mass distribution and inertia tensor of each robotic link.
   B. They specify the voltage and current limits for each servo motor in the chain.
   C. They define a coordinate frame attached to each link using four parameters: joint angle, link length, link offset, and link twist. (correct)
   D. They calculate the energy required to move the robot from one pose to another.
   _Why:_ Denavit-Hartenberg parameters define the geometry of robot links using four parameters per joint: link length, link twist, link offset, and joint angle. The matrix provided in the material corresponds to this standard form.  _Evidence:_ none

**24. [Jacobian Matrix Vector Representation in a Frame / analyze]** Analyze the role of the Jacobian matrix in robot kinematics. What does it primarily relate?
   A. It converts position coordinates directly from one frame to another without considering time derivatives.
   B. It calculates the static forces required to hold a specific pose against gravity.
   C. It represents the geometric shape of the robot's links as a function of joint angles.
   D. It relates the vector of joint velocities to the linear and angular velocity of the end-effector in a specified coordinate frame. (correct)
   _Why:_ The Jacobian maps joint velocities to end-effector linear and angular velocities. The material shows the structure of the Jacobian and its role in velocity mapping.  _Evidence:_ none

**25. [Criticality-Based Discretization for Motion Planning / understand]** What is the concept behind criticality-based discretization in motion planning?
   A. It divides time into fixed small steps regardless of the robot's position or speed.
   B. It selects sample points in the configuration space based on local geometric properties or 'criticality' to efficiently cover feasible regions. (correct)
   C. It discretizes only the Cartesian workspace, ignoring the internal joint constraints.
   D. It uses a uniform grid with fixed spacing across all dimensions of the robot's state.
   _Why:_ Criticality-based discretization (or sampling) involves selecting points based on the complexity or critical features of the configuration space to ensure efficient planning paths.  _Evidence:_ none

**26. [Multi-Step Planning Problems (Legged Robots and Manipulation) / remember]** Which type of robotic task is typically classified as a complex multi-step planning problem involving sequential state changes?
   A. Straight-line interpolation between start and end points in Cartesian space.
   B. Simple rotational movements of a single joint around its axis.
   C. Coordinated sequences of limb placements for walking or grasping that must maintain stability throughout the process. (correct)
   D. Random sampling of joint angles without regard to self-collision.
   _Why:_ The material mentions legged robots (Planet Exploration) and manipulation as complex multi-step planning problems. These involve coordinating multiple limbs or steps over time.  _Evidence:_ none

**27. [Functional Architecture of Autonomous Mobile Robots / apply]** Describe the typical functional architecture of an autonomous mobile robot regarding data flow.
   A. Sensors feed data to a perception module which processes it, followed by a planning/decision module that commands actuators to move the robot. (correct)
   B. Actuators send feedback directly to sensors to adjust their sensitivity levels in real-time.
   C. The decision-making process occurs entirely within the motor drivers without any higher-level processing.
   D. Perception and actuation are handled by separate, non-communicating independent units.
   _Why:_ Functional architecture typically involves sensing (perception), decision-making (planning/control), and actuation. The material shows sensor data feeds into perception modules for obstacle detection.  _Evidence:_ none

**28. [Laser Range Sensor Operating Principles (Time of Flight vs Phase) / understand]** How do laser range sensors typically determine distance?
   A. By counting the number of laser pulses reflected by a mirror placed at a known distance.
   B. Using acoustic waves generated by a speaker and microphone array.
   C. Measuring either the time it takes for a light pulse to return (Time of Flight) or the phase shift of a modulated continuous wave relative to the emitted signal. (correct)
   D. Analyzing the color spectrum change caused by atmospheric scattering.
   _Why:_ Laser range sensors can measure distance using Time of Flight (measuring time for pulse to return) or Phase shift methods. The material discusses sensor data and principles.  _Evidence:_ none

**29. [Feature Extraction Hierarchies for Object Recognition / analyze]** Analyze the process of feature extraction for object recognition as described in the context of vocabulary trees.
   A. Raw pixel intensity values are directly compared without any intermediate processing steps.
   B. A hierarchical process where raw data is extracted into local descriptors, which are then clustered or organized (e.g., in a vocabulary tree) to represent higher-level objects or scenes. (correct)
   C. Only global lighting conditions are analyzed to determine the presence of an object.
   D. The entire image is compressed before any feature detection occurs.
   _Why:_ Feature extraction hierarchies involve going from raw pixels to low-level features (edges), then mid-level (corners/regions), and high-level objects. Vocabulary trees partition these features for recognition.  _Evidence:_ none

**30. [Topological Map Decomposition and Representation / remember]** How is a topological map typically represented in robotics?
   A. A high-resolution metric grid that stores exact coordinates of every centimeter of the environment.
   B. A list of all identifiable landmarks with their global GPS coordinates.
   C. A 3D volumetric model including texture mapping and lighting information.
   D. A graph structure where nodes represent significant locations (places) and edges represent connectivity or traversability between them. (correct)
   _Why:_ Topological map decomposition uses nodes to represent locations and edges to represent connectivity between them, as stated in the material.  _Evidence:_ none
