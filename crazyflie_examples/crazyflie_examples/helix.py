import logging
import math
from crazyflie_py import Crazyswarm
import numpy as np

logging.basicConfig(level=logging.INFO)

ID1 = 3
ID2 = 1
TAKEOFF_HEIGHT = 0.5
MAXIMUM_HEIGHT = 1.5
TAKEOFF_DURATION = 1.2
RADIUS = 0.5
LOOKAHEAD = 0.9
HELIX_DURATION = 16.0
NUMBER_CIRCLES_ONE_WAY = 2
RATE = 5.0
CX = 0.0
CY = 0.0
compensated_radius = RADIUS / math.cos(math.pi * LOOKAHEAD / HELIX_DURATION)
initialPos1 = np.array([0.0, compensated_radius, 0.0])
initialPos2 = np.array([0.0, -compensated_radius, 0.0])
steps = int(HELIX_DURATION * RATE)

# color format 0xWWRRGGBB - [yellow, red, green]
# colors = [0x00FFFF00, 0x00FF0000, 0x0000FF00]

def circle_position(cx, cy, z, t, radius):
    w = (2.0 * math.pi * NUMBER_CIRCLES_ONE_WAY) / (HELIX_DURATION /2)
    x1 = cx + radius * math.cos((math.pi / 2) + w * t)
    x2 = cx + radius * math.cos((-math.pi / 2) + w * t)
    y1 = cy + radius * math.sin((math.pi / 2) + w * t)
    y2 = cy + radius * math.sin((-math.pi / 2) + w * t)
    if t < HELIX_DURATION / 2:
        z = TAKEOFF_HEIGHT + (2 * (MAXIMUM_HEIGHT - TAKEOFF_HEIGHT) * (t / HELIX_DURATION))
    else:
        z = MAXIMUM_HEIGHT - (2 * (MAXIMUM_HEIGHT - TAKEOFF_HEIGHT) * ((t - HELIX_DURATION / 2) / HELIX_DURATION))
    return [x1, y1, z], [x2, y2, z]


def main():
    swarm = Crazyswarm()
    timeHelper = swarm.timeHelper
    allcfs = swarm.allcfs

    allcfs.arm(True)
    timeHelper.sleep(1.5)

    points = []
    for step in range(steps + 1):
        t = min(step / RATE + LOOKAHEAD, HELIX_DURATION)
        points.append(circle_position(CX, CY, TAKEOFF_HEIGHT, t, compensated_radius))

    allcfs.crazyfliesById[ID1].takeoff(targetHeight=TAKEOFF_HEIGHT, duration=TAKEOFF_DURATION)
    allcfs.crazyfliesById[ID2].takeoff(targetHeight=TAKEOFF_HEIGHT, duration=TAKEOFF_DURATION)
    timeHelper.sleep(TAKEOFF_DURATION + 0.2)

    start_position = circle_position(CX, CY, TAKEOFF_HEIGHT, 0.0, compensated_radius)
    allcfs.crazyfliesById[ID1].goTo(initialPos1 + np.array([0, 0, TAKEOFF_HEIGHT]), yaw=0.0, duration=1.5)
    allcfs.crazyfliesById[ID2].goTo(initialPos2 + np.array([0, 0, TAKEOFF_HEIGHT]), yaw=0.0, duration=1.5)
    timeHelper.sleep(1.5)

    for pos in points:
        allcfs.crazyfliesById[ID1].goTo(pos[0], yaw=0.0, duration=LOOKAHEAD)
        allcfs.crazyfliesById[ID2].goTo(pos[1], yaw=0.0, duration=LOOKAHEAD)
        timeHelper.sleep(1.0 / RATE)

    allcfs.crazyfliesById[ID1].goTo(initialPos1 + np.array([0, 0, TAKEOFF_HEIGHT]), yaw=0.0, duration=1.5)
    allcfs.crazyfliesById[ID2].goTo(initialPos2 + np.array([0, 0, TAKEOFF_HEIGHT]), yaw=0.0, duration=1.5)
    timeHelper.sleep(1.0)

    allcfs.land(targetHeight=0.04, duration=1.0)
    timeHelper.sleep(1.5)

    allcfs.arm(False)
    timeHelper.sleep(0.5)


if __name__ == "__main__":
    main()