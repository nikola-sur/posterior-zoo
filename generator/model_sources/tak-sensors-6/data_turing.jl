# Fixed instance inputs; same constants as the Stan/PyMC tabs.
const FIRST = [1, 1, 1, 2, 2, 3, 1, 2, 3, 4, 1, 2, 3, 4]
const SECOND = [2, 3, 4, 3, 4, 4, 5, 5, 5, 5, 6, 6, 6, 6]
const MEASURED = [0.0, 0.0, 0.9266, 0.297, 0.8524, 0.0, 0.6103, 0.0, 0.2995, 0.0, 0.3631, 0.0, 0.5656, 0.0]
const ANCHORS = [0.5 0.3; 0.3 0.7]
const PRIOR_SD = 10.0
const DETECTION_SCALE = 0.3
const DISTANCE_SD = 0.02
