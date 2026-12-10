from glob import glob

from setuptools import find_packages, setup

package_name = 'trc_mcu_bridge'

setup(
    name=package_name,
    version='0.1.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages', ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        ('share/' + package_name + '/launch', glob('launch/*.launch.py')),
        ('share/' + package_name + '/config', ['config/drive.yaml']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='Ryo Shimano',
    maintainer_email='richiesss@users.noreply.github.com',
    description='MCU ブリッジ（Jetson 側）：/cmd_vel → 左右の車輪の目標速度、車輪のエンコーダ → /wheel/odometry',
    license='Apache-2.0',
    extras_require={'test': ['pytest']},
    entry_points={
        'console_scripts': [
            'base_driver_node = trc_mcu_bridge.base_driver_node:main',
        ],
    },
)
