import math

from trc_mcu_bridge import drive_math as dm


def test_round_trip_and_turn_ratio():
    p = dm.DriveParams(wheel_radius=0.15, track=0.6, turn_ratio=1.5, max_wheel_speed=1.0)
    wl, wr = dm.cmd_to_wheels(0.3, 0.4, p)
    # 回りにくさの分、速度差を大きくする：vr − vl = w·B·k
    assert abs((wr - wl) * p.wheel_radius - 0.4 * 0.6 * 1.5) < 1e-9
    v, w = dm.wheels_to_twist(wl, wr, p)
    assert abs(v - 0.3) < 1e-9 and abs(w - 0.4) < 1e-9


def test_saturation_keeps_curvature():
    p = dm.DriveParams(wheel_radius=0.1, track=0.6, turn_ratio=1.0, max_wheel_speed=0.5)
    wl, wr = dm.cmd_to_wheels(0.5, 1.0, p)
    assert max(abs(wl), abs(wr)) * p.wheel_radius <= 0.5 + 1e-9
    v, w = dm.wheels_to_twist(wl, wr, p)
    assert abs(w / v - 2.0) < 1e-9                  # 曲がり具合（w / v）は同じ


def test_side_speeds():
    names = ['front_left', 'rear_left', 'front_right', 'rear_right']
    assert dm.side_speeds(names, [1.0, 3.0, 2.0, 2.0]) == (2.0, 2.0)
    assert dm.side_speeds(['a', 'b'], [1.0, 2.0]) is None


def test_integrate_pose_straight_and_turn():
    import math
    x, y, yaw = 0.0, 0.0, 0.0
    for _ in range(100):                                  # 0.5 m/s で 2 秒まっすぐ
        x, y, yaw = dm.integrate_pose(x, y, yaw, 0.5, 0.0, 0.02)
    assert math.isclose(x, 1.0, abs_tol=1e-9) and math.isclose(y, 0.0, abs_tol=1e-9)
    for _ in range(100):                                  # その場で π/2 rad 回る
        x, y, yaw = dm.integrate_pose(x, y, yaw, 0.0, math.pi / 4, 0.02)
    assert math.isclose(yaw, math.pi / 2, abs_tol=1e-9) and math.isclose(x, 1.0, abs_tol=1e-9)
    for _ in range(1000):                                 # 半径 1 m の円を 1 周すると元に戻る
        x, y, yaw = dm.integrate_pose(x, y, yaw, 2 * math.pi / 20, 2 * math.pi / 20, 0.02)
    assert math.hypot(x - 1.0, y) < 1e-3
