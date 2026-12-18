"""Takeoff-hover-land for one CF. Useful to validate hardware config."""

from crazyflie_py import Crazyswarm


TAKEOFF_DURATION = 2.5
HOVER_DURATION = 10.0


def main():
    swarm = Crazyswarm()
    timeHelper = swarm.timeHelper
    cf = swarm.allcfs.crazyflies[0]
    print(f"Selected Crazyflie: {cf.prefix}", flush=True)

    # Crazyflie 2.1 Brushless (and Bolt-based drones) must be armed before flight.
    # Either arm using the joystick or uncomment the following lines.
    timeHelper.sleep(5.)

    cf.arm(True)
    timeHelper.sleep(2.0)

    cf.takeoff(targetHeight=0.5, duration=TAKEOFF_DURATION)
    timeHelper.sleep(TAKEOFF_DURATION + HOVER_DURATION)
    cf.land(targetHeight=0.04, duration=2.5)
    timeHelper.sleep(TAKEOFF_DURATION)

    # Disarm, if armed above (Crazyflie 2.1 Brushless and Bolt-based drones).
    cf.arm(False)


if __name__ == '__main__':
    main()

# """Starter program for the quadrotor technical test."""
# import numpy as np
# from crazyflie_py import Crazyswarm

# # Arming configuration
# ARMING_DELAY = 1.0

# # Takeoff configuration
# TAKEOFF_HEIGHT = 1.0
# TAKEOFF_DURATION = 2.5
# HOVER_DURATION = 3.0

# # Landing configuration
# LANDING_HEIGHT = 0.02
# LANDING_DURATION = 3.0

# # Circular trajectory configuration
# CIRCLE_RADIUS = 0.5
# STEPS = 10
# GOTO_DURATION = 3.0

# # Timing configuration
# COMMAND_MARGIN = 0.15


# def main():

#     swarm = Crazyswarm()
#     timeHelper = swarm.timeHelper
#     cf = swarm.allcfs.crazyflies[0]

#     print(f"Selected Crazyflie: {cf.prefix}", flush=True)

#     # ----------------------------------------------------------
#     # Arming
#     # ----------------------------------------------------------

#     print("Arming...", flush=True)

#     cf.arm(True)
#     timeHelper.sleep(ARMING_DELAY)

#     # ----------------------------------------------------------
#     # Takeoff
#     # ----------------------------------------------------------

#     print("Taking off...", flush=True)

#     cf.takeoff(
#         targetHeight=TAKEOFF_HEIGHT,
#         duration=TAKEOFF_DURATION,
#     )

#     timeHelper.sleep(TAKEOFF_DURATION + HOVER_DURATION)

#     # ----------------------------------------------------------
#     # Move to the initial circular trajectory point
#     # ----------------------------------------------------------

#     print("Moving to initial circle position...", flush=True)

#     initial_pos = np.array([
#         CIRCLE_RADIUS,
#         0.0,
#         TAKEOFF_HEIGHT
#     ])

#     cf.goTo(
#         initial_pos,
#         0.0,
#         duration=GOTO_DURATION,
#     )

#     timeHelper.sleep(GOTO_DURATION + COMMAND_MARGIN)

#     # ----------------------------------------------------------
#     # Circular trajectory
#     # ----------------------------------------------------------

#     print("Starting circular trajectory...", flush=True)

#     for i in range(1, STEPS + 1):

#         angle = 2.0 * np.pi * i / STEPS

#         x = CIRCLE_RADIUS * np.cos(angle)
#         y = CIRCLE_RADIUS * np.sin(angle)
#         z = TAKEOFF_HEIGHT

#         pos = np.array([x, y, z])

#         print(
#             f"Waypoint {i}/{STEPS}: "
#             f"x={x:.3f}, y={y:.3f}, z={z:.3f}",
#             flush=True
#         )

#         cf.goTo(
#             pos,
#             0.0,
#             duration=GOTO_DURATION,
#         )

#         timeHelper.sleep(GOTO_DURATION + COMMAND_MARGIN)

#     # ----------------------------------------------------------
#     # Return to the center
#     # ----------------------------------------------------------

#     print("Returning to center...", flush=True)

#     center_pos = np.array([
#         0.0,
#         0.0,
#         TAKEOFF_HEIGHT
#     ])

#     cf.goTo(
#         center_pos,
#         0.0,
#         duration=4.0,
#     )

#     timeHelper.sleep(4.0 + COMMAND_MARGIN)

#     # ----------------------------------------------------------
#     # Landing
#     # ----------------------------------------------------------

#     print("Landing...", flush=True)

#     cf.land(
#         targetHeight=LANDING_HEIGHT,
#         duration=LANDING_DURATION,
#     )

#     timeHelper.sleep(LANDING_DURATION + COMMAND_MARGIN)

#     # ----------------------------------------------------------
#     # Disarming
#     # ----------------------------------------------------------

#     print("Disarming...", flush=True)

#     cf.arm(False)
#     timeHelper.sleep(ARMING_DELAY)

#     print("Mission completed.", flush=True)


# if __name__ == "__main__":
#     main()