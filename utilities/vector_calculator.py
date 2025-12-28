import numpy as np

theta_one = float(input("Enter angle one in degrees: "))
theta_two = float(input("Enter angle two in degrees: "))

theta_sum = theta_one + theta_two

def orientation_matrix(theta_deg):
    theta = np.deg2rad(theta_deg)
    R = np.array([
        [np.cos(theta), -np.sin(theta), 0],
        [np.sin(theta),  np.cos(theta), 0],
        [0,              0,             1]
    ])
    
    return R

R = orientation_matrix(theta_sum)

print("Orientation Matrix:")
print(R)


theta_rad = np.deg2rad(theta_sum)
theta_one_rad = np.deg2rad(theta_one)
theta_two_rad = np.deg2rad(theta_two)

print("Coordinates:")

x = np.cos(theta_one_rad) *0.1 + np.cos(theta_rad)*0.12
y= np.sin(theta_one_rad)*0.1 + np.sin(theta_rad)*0.12
z = 0

print(f"x: {x}, y: {y}, z: {z}")