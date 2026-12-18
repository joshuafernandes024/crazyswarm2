import logging
import math
from crazyflie_py import Crazyswarm
import numpy as np

logging.basicConfig(level=logging.INFO)

ID1 = 3
ID2 = 1
ID3 = 4
LOW_HEIGHT = 0.5
TAKEOFF_HEIGHT = 1.0
HEIGHT_CHANGE = 0.3
TAKEOFF_DURATION = 1.2
RADIUS = 0.5
LOOKAHEAD = 0.9
HELIX_DURATION = 40.0
RAMP_TIME = 2.0
NUMBER_CIRCLES_ONE_WAY = 2
RATE = 5.0
CX1 = -0.15
CX2 = 0.15
CY = 0.0
compensated_radius = RADIUS / math.cos(math.pi * LOOKAHEAD / HELIX_DURATION)
initialPos1 = np.array([CX1, compensated_radius, 0.0])
initialPos2 = np.array([CX2, -compensated_radius, 0.0])
initialPos3 = np.array([0.0, 0.0, 0.0])
steps = int(HELIX_DURATION * RATE)
w = (2.0 * np.pi * NUMBER_CIRCLES_ONE_WAY) / (HELIX_DURATION /2)


# def circle_position(cx, cy, z, t, radius):
#     w = (2.0 * math.pi * NUMBER_CIRCLES_ONE_WAY) / (HELIX_DURATION /2)
#     x1 = cx + radius * math.cos((math.pi / 2) + w * t)
#     x2 = cx + radius * math.cos((-math.pi / 2) + w * -t)
#     y1 = cy + radius * math.sin((math.pi / 2) + w * t)
#     y2 = cy + radius * math.sin((-math.pi / 2) + w * -t)
#     z1 = TAKEOFF_HEIGHT + (HEIGHT_CHANGE * math.sin((w * t)))
#     z2 = TAKEOFF_HEIGHT + (HEIGHT_CHANGE * math.sin((w * -t)))
#     return [x1, y1, z1], [x2, y2, z2]


def circle_position(cx, cy, t, radius, direction, phase):
    x = cx + radius * np.cos(direction * w * t + phase)
    y = cy + radius * np.sin(direction * w * t + phase)
    z = TAKEOFF_HEIGHT + (HEIGHT_CHANGE * np.sin((direction * w * t)))
    return [x, y, z]


def main():
    swarm = Crazyswarm()
    timeHelper = swarm.timeHelper
    allcfs = swarm.allcfs

    allcfs.arm(True)
    timeHelper.sleep(1.5)

    points1 = []
    points2 = []
    for step in range(steps + 1):
        t_now = step / RATE
        lead_time = LOOKAHEAD * min(1.0, t_now / RAMP_TIME)
        t = min(t_now + lead_time, HELIX_DURATION)
        points1.append(circle_position(CX1, CY, t, compensated_radius, direction=1, phase=np.pi/2))
        points2.append(circle_position(CX2, CY, t, compensated_radius, direction=-1, phase=-np.pi/2))
    logging.info(points1)
    logging.info(points2)

    allcfs.crazyfliesById[ID1].takeoff(targetHeight=TAKEOFF_HEIGHT, duration=TAKEOFF_DURATION)
    allcfs.crazyfliesById[ID2].takeoff(targetHeight=TAKEOFF_HEIGHT, duration=TAKEOFF_DURATION)
    allcfs.crazyfliesById[ID3].takeoff(targetHeight=LOW_HEIGHT, duration=TAKEOFF_DURATION)
    timeHelper.sleep(TAKEOFF_DURATION + 1.5)

    allcfs.crazyfliesById[ID1].goTo(initialPos1 + np.array([0, 0, TAKEOFF_HEIGHT]), yaw=0.0, duration=2.5)
    allcfs.crazyfliesById[ID2].goTo(initialPos2 + np.array([0, 0, TAKEOFF_HEIGHT]), yaw=0.0, duration=2.5)
    allcfs.crazyfliesById[ID3].goTo(initialPos3 + np.array([0, 0, LOW_HEIGHT]), yaw=0.0, duration=2.5)
    timeHelper.sleep(3.5)

    for pos1, pos2 in zip(points1, points2):
        allcfs.crazyfliesById[ID1].goTo(pos1, yaw=0.0, duration=LOOKAHEAD)
        allcfs.crazyfliesById[ID2].goTo(pos2, yaw=0.0, duration=LOOKAHEAD)
        timeHelper.sleep(1.0 / RATE)

    allcfs.crazyfliesById[ID1].goTo(initialPos1 + np.array([0, 0, TAKEOFF_HEIGHT]), yaw=0.0, duration=2.5)
    allcfs.crazyfliesById[ID2].goTo(initialPos2 + np.array([0, 0, TAKEOFF_HEIGHT]), yaw=0.0, duration=2.5)
    allcfs.crazyfliesById[ID3].goTo(initialPos3 + np.array([0, 0, LOW_HEIGHT]), yaw=0.0, duration=2.5)
    timeHelper.sleep(3.5)

    allcfs.land(targetHeight=0.04, duration=4.0)
    timeHelper.sleep(5.0)

    allcfs.arm(False)
    timeHelper.sleep(1.0)


if __name__ == "__main__":
    main()