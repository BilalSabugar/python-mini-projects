import numpy as np

def calculate_ee_orientation(a):
    # """
    # Calculate end-effector orientation from joint angles.
    
    # :param jointangles: List of joint angles [rad]
    # :return: 3x3 rotation matrix
    # """
    TX,TY,TZ = np.deg2rad(64.95),np.deg2rad(-42.45),np.deg2rad(-44.47)
    RX=np.array([
        [np.cos(TX),-np.sin(TX),0],
        [np.sin(TX),np.cos(TX),0],
        [0,0,1]
    ])
    RY=np.array([
        [np.cos(TY),-np.sin(TY),0],
        [np.sin(TY),np.cos(TY),0],
        [0,0,1]
    ])
    RZ=np.array([
        [np.cos(TZ),-np.sin(TZ),0],
        [np.sin(TZ),np.cos(TZ),0],
        [0,0,1]
    ])

    R=RX@RY@RZ
    return R
s = calculate_ee_orientation(1)
print(s)