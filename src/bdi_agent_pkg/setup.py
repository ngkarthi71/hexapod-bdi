from setuptools import find_packages, setup

package_name = 'bdi_agent_pkg'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='karthi',
    maintainer_email='karthi@todo.todo',
    description='BDI Agent and Hardware Diagnostic Package',
    license='Apache-2.0',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'bdi_node = bdi_agent_pkg.bdi_agent:main',
            'test_hardware = bdi_agent_pkg.hardware_tester:main',
            'freenove_muscle = bdi_agent_pkg.freenove_muscle:main',
            'teleop_keyboard = bdi_agent_pkg.teleop_keyboard:main',
            'motion_controller = bdi_agent_pkg.motion_controller:main',
            'teleop_cmd_vel = bdi_agent_pkg.teleop_cmd_vel:main',
            'ultrasonic_node = bdi_agent_pkg.ultrasonic_node:main',
            'reactive_agent = bdi_agent_pkg.reactive_agent:main',
            'simulation_reactive_agent = bdi_agent_pkg.simulation_reactive_agent:main',
        ],
    },
)
