from crazyflie_py import Crazyswarm


TAKEOFF_DURATION = 2.5
HOVER_DURATION = 1.0
Z_DISTANCE = 1.5


def main():
    swarm = Crazyswarm()
    timeHelper = swarm.timeHelper
    cf = swarm.allcfs.crazyflies[0]

    # Crazyflie 2.1 Brushless (and Bolt-based drones) must be armed before flight.
    # Either arm using the joystick or uncomment the following lines.
    cf.arm(True)
    timeHelper.sleep(10.0)

    cf.takeoff(targetHeight=0.5, duration=TAKEOFF_DURATION)
    timeHelper.sleep(TAKEOFF_DURATION + HOVER_DURATION)
    for i in range (4):
        cf.goTo([0.0, 0.0, Z_DISTANCE], yaw=0.0, duration=3.0)
        timeHelper.sleep(3.0 + HOVER_DURATION)
        cf.goTo([0.0, 0.0, 0.5], yaw=0.0, duration=3.0)
        timeHelper.sleep(3.0 + HOVER_DURATION)
    cf.land(targetHeight=0.04, duration=2.5)
    timeHelper.sleep(TAKEOFF_DURATION)

    # Disarm, if armed above (Crazyflie 2.1 Brushless and Bolt-based drones).
    cf.arm(False)
    timeHelper.sleep(1.0)


if __name__ == '__main__':
    main()
