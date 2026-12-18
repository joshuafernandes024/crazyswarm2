# import math
# from crazyflie_py import Crazyswarm
# import numpy as np

# TAKEOFF_HEIGHT = 0.5
# TAKEOFF_DURATION = 1.2
# RADIUS = 0.5
# CIRCLE_DURATION = 10.0
# RATE = 5.0
# LOOKAHEAD = 1.0
# CX = 0.0
# CY = 0.0


# def circle_position(cx, cy, z, t, radius):
#     w = 2.0 * math.pi / CIRCLE_DURATION
#     x = cx + radius * math.cos(w * t)
#     y = cy + radius * math.sin(w * t)
#     return [x, y, z]


# def main():
#     swarm = Crazyswarm()
#     timeHelper = swarm.timeHelper
#     cf = swarm.allcfs.crazyflies[0]

#     cf.arm(True)
#     timeHelper.sleep(1.5)

#     compensated_radius = RADIUS / math.cos(math.pi * LOOKAHEAD / CIRCLE_DURATION)
#     steps = int(CIRCLE_DURATION * RATE)

#     points = []
#     for step in range(steps + 1):
#         t = min(step / RATE + LOOKAHEAD, CIRCLE_DURATION)
#         points.append(circle_position(CX, CY, TAKEOFF_HEIGHT, t, compensated_radius))

#     cf.takeoff(targetHeight=TAKEOFF_HEIGHT, duration=TAKEOFF_DURATION)
#     timeHelper.sleep(TAKEOFF_DURATION + 0.2)

#     start_position = circle_position(CX, CY, TAKEOFF_HEIGHT, 0.0, compensated_radius)
#     cf.goTo(start_position, yaw=0.0, duration=1.5)
#     timeHelper.sleep(1.5)

#     for pos in points:
#         cf.goTo(pos, yaw=0.0, duration=LOOKAHEAD)
#         timeHelper.sleep(1.0 / RATE)

#     cf.goTo([CX, CY, TAKEOFF_HEIGHT], yaw=0.0, duration=1.5)
#     timeHelper.sleep(1.6)

#     cf.land(targetHeight=0.04, duration=1.0)
#     timeHelper.sleep(1.2)

#     cf.arm(False)
#     timeHelper.sleep(0.5)


# if __name__ == "__main__":
#     main()

import logging
import math
from crazyflie_py import Crazyswarm
import numpy as np

logging.basicConfig(level=logging.INFO)

TAKEOFF_HEIGHT = 0.5
TAKEOFF_DURATION = 1.2
RADIUS = 0.5
CIRCLE_DURATION = 120.0
RATE = 2.0
CX = 0.0
CY = 0.0


def circle_position(cx, cy, z, t, radius):
    w = 2.0 * math.pi / CIRCLE_DURATION
    x = cx + radius * math.cos(w * t)
    y = cy + radius * math.sin(w * t)
    return [x, y, z]


def main():
    swarm = Crazyswarm()
    timeHelper = swarm.timeHelper
    cf = swarm.allcfs.crazyflies[0]

    cf.arm(True)
    timeHelper.sleep(1.5)

    steps = int(CIRCLE_DURATION * RATE)

    points = []
    for step in range(steps + 1):
        t = min(step / RATE, CIRCLE_DURATION)
        points.append(circle_position(CX, CY, TAKEOFF_HEIGHT, t, RADIUS))

    cf.takeoff(targetHeight=TAKEOFF_HEIGHT, duration=TAKEOFF_DURATION)
    timeHelper.sleep(TAKEOFF_DURATION + 0.2)

    start_position = circle_position(CX, CY, TAKEOFF_HEIGHT, 0.0, RADIUS)
    cf.goTo(start_position, yaw=0.0, duration=1.5)
    timeHelper.sleep(1.5)

    for step, pos in enumerate(points):
        cf.goTo(pos, yaw=0.0, duration=(1.0 / RATE))
        timeHelper.sleep(1.0 / RATE)
        err = np.linalg.norm(np.array(cf.position, dtype=float) - np.array(pos))
        logging.info(f"Step {step}: error = {err:.4f} m")

    cf.goTo([CX + RADIUS, CY, TAKEOFF_HEIGHT], yaw=0.0, duration=1.5)
    timeHelper.sleep(1.6)

    cf.land(targetHeight=0.04, duration=1.0)
    timeHelper.sleep(1.2)

    cf.arm(False)
    timeHelper.sleep(0.5)


if __name__ == "__main__":
    main()