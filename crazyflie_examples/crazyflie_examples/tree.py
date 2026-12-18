import logging
import math
from crazyflie_py import Crazyswarm
import numpy as np

logging.basicConfig(level=logging.INFO)

ID1 = 3
ID2 = 1
ID3 = 4
TAKEOFF_HEIGHT1 = 0.5
TAKEOFF_HEIGHT2 = 1.0
TAKEOFF_HEIGHT3 = 1.5
TAKEOFF_DURATION = 1.2
RADIUS1 = 0.75
RADIUS2 = 0.45
RADIUS3 = 0.15
LOOKAHEAD = 0.9
TOTAL_DURATION = 60.0
NUMBER_CIRCLES = 15
RATE = 5.0
CX = 0.0
CY = 0.0
compensated_radius1 = RADIUS1 / math.cos(math.pi * LOOKAHEAD / TOTAL_DURATION)
compensated_radius2 = RADIUS2 / math.cos(math.pi * LOOKAHEAD / TOTAL_DURATION)
compensated_radius3 = RADIUS3 / math.cos(math.pi * LOOKAHEAD / TOTAL_DURATION)
initialPos1 = np.array([0.0, compensated_radius1, 0.0])
initialPos2 = np.array([0.0, -compensated_radius2, 0.0])
initialPos3 = np.array([compensated_radius3, 0.0, 0.0])
steps = int(TOTAL_DURATION * RATE)


def circle_position(cx, cy, z1, z2, z3, t):
    w = (2.0 * math.pi * NUMBER_CIRCLES) / TOTAL_DURATION
    x1 = cx + compensated_radius1 * math.cos((math.pi / 2) + w * t)
    x2 = cx + compensated_radius2 * math.cos((math.pi / 2) + w * t)
    x3 = cx + compensated_radius3 * math.cos((math.pi / 2) + w * t)
    y1 = cy + compensated_radius1 * math.sin((math.pi / 2) + w * t)
    y2 = cy + compensated_radius2 * math.sin((math.pi / 2) + w * t)
    y3 = cy + compensated_radius3 * math.sin((math.pi / 2) + w * t)
    return [x1, y1, z1], [x2, y2, z2], [x3, y3, z3]


def main():
    swarm = Crazyswarm()
    timeHelper = swarm.timeHelper
    allcfs = swarm.allcfs

    allcfs.arm(True)
    timeHelper.sleep(5)

    points = []
    for step in range(steps + 1):
        t = min(step / RATE + LOOKAHEAD, TOTAL_DURATION)
        points.append(circle_position(CX, CY, TAKEOFF_HEIGHT1, TAKEOFF_HEIGHT2, TAKEOFF_HEIGHT3, t))

    allcfs.crazyfliesById[ID1].takeoff(targetHeight=TAKEOFF_HEIGHT1, duration=TAKEOFF_DURATION)
    allcfs.crazyfliesById[ID2].takeoff(targetHeight=TAKEOFF_HEIGHT2, duration=TAKEOFF_DURATION)
    allcfs.crazyfliesById[ID3].takeoff(targetHeight=TAKEOFF_HEIGHT3, duration=TAKEOFF_DURATION)
    timeHelper.sleep(TAKEOFF_DURATION + 0.2)

    start_position = circle_position(CX, CY, TAKEOFF_HEIGHT1, TAKEOFF_HEIGHT2, TAKEOFF_HEIGHT3, 0.0)
    allcfs.crazyfliesById[ID1].goTo(initialPos1 + np.array([0, 0, TAKEOFF_HEIGHT1]), yaw=0.0, duration=1.5)
    allcfs.crazyfliesById[ID2].goTo(-initialPos2 + np.array([0, 0, TAKEOFF_HEIGHT2]), yaw=0.0, duration=1.5)
    allcfs.crazyfliesById[ID3].goTo(initialPos3 + np.array([0, 0, TAKEOFF_HEIGHT3]), yaw=0.0, duration=1.5)
    timeHelper.sleep(1.5)

    for pos in points:
        allcfs.crazyfliesById[ID1].goTo(pos[0], yaw=0.0, duration=LOOKAHEAD)
        allcfs.crazyfliesById[ID2].goTo(pos[1], yaw=0.0, duration=LOOKAHEAD)
        allcfs.crazyfliesById[ID3].goTo(pos[2], yaw=0.0, duration=LOOKAHEAD)
        timeHelper.sleep(1.0 / RATE)

    allcfs.crazyfliesById[ID1].goTo(initialPos1 + np.array([0, 0, TAKEOFF_HEIGHT1]), yaw=0.0, duration=1.5)
    allcfs.crazyfliesById[ID2].goTo(initialPos2 + np.array([0, 0, TAKEOFF_HEIGHT2]), yaw=0.0, duration=1.5)
    allcfs.crazyfliesById[ID3].goTo(initialPos3 + np.array([0, 0, TAKEOFF_HEIGHT3]), yaw=0.0, duration=1.5)
    timeHelper.sleep(3.0)

    allcfs.land(targetHeight=0.04, duration=3.0)
    timeHelper.sleep(3.5)

    allcfs.arm(False)
    timeHelper.sleep(0.5)


if __name__ == "__main__":
    main()