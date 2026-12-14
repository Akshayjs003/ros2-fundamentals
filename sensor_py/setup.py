from glob import glob

from setuptools import find_packages, setup

package_name = 'sensor_py'

setup(
    name=package_name,
    version='0.1.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        ('share/' + package_name + '/launch', glob('launch/*.launch.py')),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='Akshay Prakash J S',
    maintainer_email='133221320+Akshayjs003@users.noreply.github.com',
    description='Simulated temperature sensor, fan controller and fan speed client (ROS 2, Python)',
    license='MIT',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
            'temperature_publisher = sensor_py.temperature_publisher:main',
            'fan_controller = sensor_py.fan_controller:main',
            'fan_speed_client = sensor_py.fan_speed_client:main',
        ],
    },
)
