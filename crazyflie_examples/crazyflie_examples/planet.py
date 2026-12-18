import logging
import math
from crazyflie_py import Crazyswarm
import numpy as np

logging.basicConfig(level=logging.INFO)

ID1 = 3
ID2 = 1
ID3 = 4
TAKEOFF_HEIGHT = 0.5
MAXIMUM_HEIGHT = 1.5
MIDDLE_HEIGHT = (TAKEOFF_HEIGHT + MAXIMUM_HEIGHT) / 2
TAKEOFF_DURATION = 1.2
RADIUS = 0.5
LARGE_RADIUS = 0.75
LOOKAHEAD = 0.9
HELIX_DURATION = 60.0
NUMBER_CIRCLES_ONE_WAY = 6
RATE = 5.0
CX = 0.0
CY = 0.0
initialPos1 = np.array([0.0, 0.5, 0.0])
initialPos2 = np.array([0.0, -0.5, 0.0])
initialPos3 = np.array([0.5, 0.0, 0.0])
steps = int(HELIX_DURATION * RATE)

# color format 0xWWRRGGBB - [yellow, red, green]
# colors = [0x00FFFF00, 0x00FF0000, 0x0000FF00]

def sphere_position(cx, cy, z, t, radius_max):
    w_sphere = (2.0 * math.pi * NUMBER_CIRCLES_ONE_WAY) / (HELIX_DURATION /2)
    w_circle = (2.0 * math.pi * NUMBER_CIRCLES_ONE_WAY) / HELIX_DURATION 
    radius_current = radius_max * math.sin(math.pi * t / HELIX_DURATION)
    x1 = cx + radius_current * math.cos((math.pi / 2) + w_sphere * t)
    x2 = cx + radius_current * math.cos((-math.pi / 2) + w_sphere * t)
    x3 = cx + LARGE_RADIUS * math.cos(w_sphere * t)
    y1 = cy + radius_current * math.sin((math.pi / 2) + w_sphere * t)
    y2 = cy + radius_current * math.sin((-math.pi / 2) + w_sphere * t)
    y3 = cy + LARGE_RADIUS * math.sin(w_sphere * t)
    z1 = TAKEOFF_HEIGHT + (MAXIMUM_HEIGHT - TAKEOFF_HEIGHT) * ((1 - math.cos(math.pi * t / HELIX_DURATION)) / 2)
    z2 = TAKEOFF_HEIGHT + (MAXIMUM_HEIGHT - TAKEOFF_HEIGHT) * ((1 + math.cos(math.pi * t / HELIX_DURATION)) / 2)
    z3 = MIDDLE_HEIGHT
    return [x1, y1, z1], [x2, y2, z2], [x3, y3, z3]


def main():
    swarm = Crazyswarm()
    timeHelper = swarm.timeHelper
    allcfs = swarm.allcfs

    allcfs.arm(True)
    timeHelper.sleep(1.5)

    points = []
    for step in range(steps + 1):
        t = min(step / RATE + LOOKAHEAD, HELIX_DURATION)
        points.append(sphere_position(CX, CY, TAKEOFF_HEIGHT, t, RADIUS))

    allcfs.crazyfliesById[ID1].takeoff(targetHeight=TAKEOFF_HEIGHT, duration=TAKEOFF_DURATION)
    allcfs.crazyfliesById[ID2].takeoff(targetHeight=MAXIMUM_HEIGHT, duration=TAKEOFF_DURATION)
    allcfs.crazyfliesById[ID3].takeoff(targetHeight=MIDDLE_HEIGHT, duration=TAKEOFF_DURATION)
    timeHelper.sleep(TAKEOFF_DURATION + 0.2)

    start_position = sphere_position(CX, CY, TAKEOFF_HEIGHT, 0.0, RADIUS)
    allcfs.crazyfliesById[ID1].goTo(np.array([0, 0, TAKEOFF_HEIGHT]), yaw=0.0, duration=1.5)
    allcfs.crazyfliesById[ID2].goTo(np.array([0, 0, MAXIMUM_HEIGHT]), yaw=0.0, duration=1.5)
    allcfs.crazyfliesById[ID3].goTo(np.array([LARGE_RADIUS, 0, MIDDLE_HEIGHT]), yaw=0.0, duration=1.5)
    timeHelper.sleep(1.5)

    for pos in points:
        allcfs.crazyfliesById[ID1].goTo(pos[0], yaw=0.0, duration=LOOKAHEAD)
        allcfs.crazyfliesById[ID2].goTo(pos[1], yaw=0.0, duration=LOOKAHEAD)
        allcfs.crazyfliesById[ID3].goTo(pos[2], yaw=0.0, duration=LOOKAHEAD)
        timeHelper.sleep(1.0 / RATE)

    allcfs.crazyfliesById[ID1].goTo(initialPos1 + np.array([0, 0, MAXIMUM_HEIGHT]), yaw=0.0, duration=1.5)
    allcfs.crazyfliesById[ID2].goTo(initialPos2 + np.array([0, 0, TAKEOFF_HEIGHT]), yaw=0.0, duration=1.5)
    allcfs.crazyfliesById[ID3].goTo(initialPos3 + np.array([0, 0, MIDDLE_HEIGHT]), yaw=0.0, duration=1.5)
    timeHelper.sleep(1.5)

    allcfs.land(targetHeight=0.04, duration=3.0)
    timeHelper.sleep(3.5)

    allcfs.arm(False)
    timeHelper.sleep(0.5)


if __name__ == "__main__":
    main()