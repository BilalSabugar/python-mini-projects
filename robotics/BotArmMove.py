# Challenge C10: Combined Position and Velocity Control
import numpy as np
import time
from time import sleep
from robot_core.robot_model import Robot
from esp_bridge import ESPActuatorController as ActuatorController
from esp_bridge import OperatingMode
"""
CHALLENGE OVERVIEW:
------------------
In this challenge, you'll program a robot to:
1. Control the first joint in velocity mode through a specific angle range
2. Control the second joint in position mode with a sinusoidal motion pattern
"""


# Global flag to signal code termination
stop_requested = False


def stop_code():
    """
    Sets the stop_requested flag to True to safely terminate execution.
    """
    global stop_requested
    stop_requested = True
    print("Stop requested - execution will terminate at next loop iteration.")


def run_challenge(actuator_controller):
    """
    Control first joint in velocity mode with constant speed through 60° to 120° range
    Control second joint in position mode with sinusoidal motion through ±30° range
    """
    global stop_requested
    stop_requested = False  # Reset flag at the start
    
    duration = 15.0  # Total runtime in seconds
    update_rate = 0.1  # Control loop update rate in seconds
    
    try:
        # Joint IDs
        joint1_id = 1
        joint2_id = 2
        
        # --- Setup for Joint 1 (Velocity Control) ---
        actuator_controller.disable_torque(joint1_id)
        time.sleep(0.01)
        actuator_controller.change_operating_mode(joint1_id, OperatingMode.VELOCITY.value)
        time.sleep(0.01)
        actuator_controller.enable_torque(joint1_id)
        time.sleep(0.01)
        # Final aggressive PD-gains for velocity tracking
        actuator_controller.set_position_p_gain(joint1_id, 3000)
        time.sleep(0.01)
        actuator_controller.set_position_d_gain(joint1_id, 6000)
        time.sleep(0.01)



        # --- Setup for Joint 2 (Position Control) ---
        actuator_controller.disable_torque(joint2_id)
        time.sleep(0.01)
        actuator_controller.change_operating_mode(joint2_id, OperatingMode.POSITION.value)
        time.sleep(0.01)
        actuator_controller.enable_torque(joint2_id)
        time.sleep(0.01)
        # Tuned PD-gains for slower, more accurate tracking
        actuator_controller.set_position_p_gain(joint2_id, 2500)
        time.sleep(0.01)
        actuator_controller.set_position_d_gain(joint2_id, 1200)
        time.sleep(0.01)


        # Motion parameters for Joint 1
        j1_velocity_rad_s = 0.5
        j1_min_angle_rad = np.deg2rad(60)
        j1_max_angle_rad = np.deg2rad(120)
        j1_direction = 1  # 1 for forward, -1 for reverse


        # Motion parameters for Joint 2
        j2_amplitude_rad = np.deg2rad(30)
        j2_frequency_hz = 0.25 # Slow down the frequency for better tracking
        j2_center_angle_rad = 0 


        # Start timing
        start_time = time.time()
        
        # Set initial velocity for Joint 1
        velocity_raw = actuator_controller.convert_velocity_to_raw(joint1_id, j1_velocity_rad_s * j1_direction)
        actuator_controller.set_velocity(joint1_id, velocity_raw)


        while (time.time() - start_time) < duration:
            if stop_requested:
                print("Stop requested - terminating execution")
                break
            
            current_time = time.time()
            elapsed_time = current_time - start_time


            # --- Joint 1 Velocity Control Logic ---
            current_angle_j1 = actuator_controller.relative_joint_angle(joint1_id)


            if current_angle_j1 >= j1_max_angle_rad and j1_direction == 1:
                j1_direction = -1
                velocity_raw = actuator_controller.convert_velocity_to_raw(joint1_id, j1_velocity_rad_s * j1_direction)
                actuator_controller.set_velocity(joint1_id, velocity_raw)
            elif current_angle_j1 <= j1_min_angle_rad and j1_direction == -1:
                j1_direction = 1
                velocity_raw = actuator_controller.convert_velocity_to_raw(joint1_id, j1_velocity_rad_s * j1_direction)
                actuator_controller.set_velocity(joint1_id, velocity_raw)


            # --- Joint 2 Position Control Logic ---
            target_angle_j2 = j2_center_angle_rad + j2_amplitude_rad * np.sin(2 * np.pi * j2_frequency_hz * elapsed_time)
            angle_raw_j2 = actuator_controller.relative_joint_angle_to_raw(joint2_id, target_angle_j2)
            actuator_controller.set_position(joint2_id, angle_raw_j2)
                
            time.sleep(update_rate)


        if stop_requested:
            print("Execution was terminated by user request.")
        
        final_pos_j1 = np.rad2deg(actuator_controller.relative_joint_angle(joint1_id))
        final_pos_j2 = np.rad2deg(actuator_controller.relative_joint_angle(joint2_id))


        return {
            "joint1_final_position_deg": final_pos_j1,
            "joint2_final_position_deg": final_pos_j2
        }
           
    finally:
        print("Cleaning up...")
        # Safely stop motors and disable torque
        actuator_controller.set_velocity(joint1_id, 0)
        time.sleep(0.05)
        actuator_controller.disable_torque(joint1_id)
        actuator_controller.disable_torque(joint2_id)
        print("Cleanup complete.")



if __name__ == "__main__":
    try:
        actuator_controller = ActuatorController('actuator_config.json')
        results = run_challenge(actuator_controller)
        print(f"Challenge results: {results}")
    except Exception as e:
        print(f"An error occurred: {e}")
    finally:
        if 'actuator_controller' in locals() and hasattr(actuator_controller, 'port_handler') and actuator_controller.port_handler.is_open:
            actuator_controller.close()
            print("Actuator controller closed.")


