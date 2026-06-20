# Install script for directory: /home/karthi/ros2_ws/src/hexapod_pkg

# Set the install prefix
if(NOT DEFINED CMAKE_INSTALL_PREFIX)
  set(CMAKE_INSTALL_PREFIX "/home/karthi/ros2_ws/install/hexapod_pkg")
endif()
string(REGEX REPLACE "/$" "" CMAKE_INSTALL_PREFIX "${CMAKE_INSTALL_PREFIX}")

# Set the install configuration name.
if(NOT DEFINED CMAKE_INSTALL_CONFIG_NAME)
  if(BUILD_TYPE)
    string(REGEX REPLACE "^[^A-Za-z0-9_]+" ""
           CMAKE_INSTALL_CONFIG_NAME "${BUILD_TYPE}")
  else()
    set(CMAKE_INSTALL_CONFIG_NAME "")
  endif()
  message(STATUS "Install configuration: \"${CMAKE_INSTALL_CONFIG_NAME}\"")
endif()

# Set the component getting installed.
if(NOT CMAKE_INSTALL_COMPONENT)
  if(COMPONENT)
    message(STATUS "Install component: \"${COMPONENT}\"")
    set(CMAKE_INSTALL_COMPONENT "${COMPONENT}")
  else()
    set(CMAKE_INSTALL_COMPONENT)
  endif()
endif()

# Install shared libraries without execute permission?
if(NOT DEFINED CMAKE_INSTALL_SO_NO_EXE)
  set(CMAKE_INSTALL_SO_NO_EXE "1")
endif()

# Is this installation the result of a crosscompile?
if(NOT DEFINED CMAKE_CROSSCOMPILING)
  set(CMAKE_CROSSCOMPILING "FALSE")
endif()

# Set default install directory permissions.
if(NOT DEFINED CMAKE_OBJDUMP)
  set(CMAKE_OBJDUMP "/usr/bin/objdump")
endif()

if(CMAKE_INSTALL_COMPONENT STREQUAL "Unspecified" OR NOT CMAKE_INSTALL_COMPONENT)
  file(INSTALL DESTINATION "${CMAKE_INSTALL_PREFIX}/share/hexapod_pkg/environment" TYPE FILE FILES "/home/karthi/ros2_ws/build/hexapod_pkg/ament_cmake_environment_hooks/pythonpath.sh")
endif()

if(CMAKE_INSTALL_COMPONENT STREQUAL "Unspecified" OR NOT CMAKE_INSTALL_COMPONENT)
  file(INSTALL DESTINATION "${CMAKE_INSTALL_PREFIX}/share/hexapod_pkg/environment" TYPE FILE FILES "/home/karthi/ros2_ws/build/hexapod_pkg/ament_cmake_environment_hooks/pythonpath.dsv")
endif()

if(CMAKE_INSTALL_COMPONENT STREQUAL "Unspecified" OR NOT CMAKE_INSTALL_COMPONENT)
  file(INSTALL DESTINATION "${CMAKE_INSTALL_PREFIX}/lib/python3.12/site-packages/hexapod_pkg-0.0.0-py3.12.egg-info" TYPE DIRECTORY FILES "/home/karthi/ros2_ws/build/hexapod_pkg/ament_cmake_python/hexapod_pkg/hexapod_pkg.egg-info/")
endif()

if(CMAKE_INSTALL_COMPONENT STREQUAL "Unspecified" OR NOT CMAKE_INSTALL_COMPONENT)
  file(INSTALL DESTINATION "${CMAKE_INSTALL_PREFIX}/lib/python3.12/site-packages/hexapod_pkg" TYPE DIRECTORY FILES "/home/karthi/ros2_ws/src/hexapod_pkg/hexapod_pkg/" REGEX "/[^/]*\\.pyc$" EXCLUDE REGEX "/\\_\\_pycache\\_\\_$" EXCLUDE)
endif()

if(CMAKE_INSTALL_COMPONENT STREQUAL "Unspecified" OR NOT CMAKE_INSTALL_COMPONENT)
  execute_process(
        COMMAND
        "/usr/bin/python3" "-m" "compileall"
        "/home/karthi/ros2_ws/install/hexapod_pkg/lib/python3.12/site-packages/hexapod_pkg"
      )
endif()

if(CMAKE_INSTALL_COMPONENT STREQUAL "Unspecified" OR NOT CMAKE_INSTALL_COMPONENT)
  file(INSTALL DESTINATION "${CMAKE_INSTALL_PREFIX}/share/hexapod_pkg" TYPE DIRECTORY FILES
    "/home/karthi/ros2_ws/src/hexapod_pkg/config"
    "/home/karthi/ros2_ws/src/hexapod_pkg/description_hexapod"
    "/home/karthi/ros2_ws/src/hexapod_pkg/launch"
    "/home/karthi/ros2_ws/src/hexapod_pkg/worlds"
    "/home/karthi/ros2_ws/src/hexapod_pkg/meshes"
    "/home/karthi/ros2_ws/src/hexapod_pkg/models"
    "/home/karthi/ros2_ws/src/hexapod_pkg/launch_sim"
    "/home/karthi/ros2_ws/src/hexapod_pkg/launch_pi"
    "/home/karthi/ros2_ws/src/hexapod_pkg/hexapod_pkg"
    )
endif()

if(CMAKE_INSTALL_COMPONENT STREQUAL "Unspecified" OR NOT CMAKE_INSTALL_COMPONENT)
  file(INSTALL DESTINATION "${CMAKE_INSTALL_PREFIX}/lib/hexapod_pkg" TYPE PROGRAM FILES
    "/home/karthi/ros2_ws/src/hexapod_pkg/hexapod_pkg/dds_nodes/dds_cmd_talker.py"
    "/home/karthi/ros2_ws/src/hexapod_pkg/hexapod_pkg/dds_nodes/dds_sensors_fast_listener.py"
    "/home/karthi/ros2_ws/src/hexapod_pkg/hexapod_pkg/dds_nodes/dds_sensors_reliable_listener.py"
    "/home/karthi/ros2_ws/src/hexapod_pkg/hexapod_pkg/gazebo_nodes/gz_ir_emulator.py"
    "/home/karthi/ros2_ws/src/hexapod_pkg/hexapod_pkg/gazebo_nodes/gz_hexapod_low_level_control.py"
    "/home/karthi/ros2_ws/src/hexapod_pkg/hexapod_pkg/localization_and_orientation_nodes/compute_gps_to_local_xy.py"
    "/home/karthi/ros2_ws/src/hexapod_pkg/hexapod_pkg/localization_and_orientation_nodes/compute_heading.py"
    "/home/karthi/ros2_ws/src/hexapod_pkg/hexapod_pkg/localization_and_orientation_nodes/compute_estimate_xy.py"
    "/home/karthi/ros2_ws/src/hexapod_pkg/hexapod_pkg/sensors_interfaces_nodes/compute_ultrasonic_ranges.py"
    "/home/karthi/ros2_ws/src/hexapod_pkg/hexapod_pkg/master_nodes/master_monitor.py"
    "/home/karthi/ros2_ws/src/hexapod_pkg/hexapod_pkg/camera_nodes/web_camera_node.py"
    "/home/karthi/ros2_ws/src/hexapod_pkg/hexapod_pkg/image_recognition_nodes/cube_viewer_classic_vision.py"
    "/home/karthi/ros2_ws/src/hexapod_pkg/hexapod_pkg/image_recognition_nodes/cube_viewer_yolo.py"
    "/home/karthi/ros2_ws/src/hexapod_pkg/hexapod_pkg/image_recognition_nodes/ball_viewer_yolo_follower.py"
    "/home/karthi/ros2_ws/src/hexapod_pkg/hexapod_pkg/image_recognition_nodes/ball_viewer_yolo_swarm.py"
    "/home/karthi/ros2_ws/src/hexapod_pkg/hexapod_pkg/teleop_nodes/teleop_hexapod_sim.py"
    "/home/karthi/ros2_ws/src/hexapod_pkg/hexapod_pkg/teleop_nodes/teleop_hexapod_real.py"
    "/home/karthi/ros2_ws/src/hexapod_pkg/hexapod_pkg/navigation_nodes/target_navigation_with_obstacle_avoidance.py"
    "/home/karthi/ros2_ws/src/hexapod_pkg/hexapod_pkg/navigation_nodes/follower_navigation_node.py"
    "/home/karthi/ros2_ws/src/hexapod_pkg/hexapod_pkg/navigation_nodes/swarm_navigation_with_obstacle_avoidance.py"
    "/home/karthi/ros2_ws/src/hexapod_pkg/hexapod_pkg/social_robot_nodes/hand_gesture_node.py"
    "/home/karthi/ros2_ws/src/hexapod_pkg/hexapod_pkg/config_topics_and_parameters.py"
    "/home/karthi/ros2_ws/src/hexapod_pkg/hexapod_pkg/read_sensors_nodes/command_listener_node.py"
    "/home/karthi/ros2_ws/src/hexapod_pkg/hexapod_pkg/read_sensors_nodes/phone_read_gps.py"
    "/home/karthi/ros2_ws/src/hexapod_pkg/hexapod_pkg/read_sensors_nodes/phone_read_imu.py"
    "/home/karthi/ros2_ws/src/hexapod_pkg/hexapod_pkg/read_sensors_nodes/phone_read_magnetometer.py"
    "/home/karthi/ros2_ws/src/hexapod_pkg/hexapod_pkg/read_sensors_nodes/phone_read_heading.py"
    "/home/karthi/ros2_ws/src/hexapod_pkg/hexapod_pkg/read_sensors_nodes/read_gps_node.py"
    "/home/karthi/ros2_ws/src/hexapod_pkg/hexapod_pkg/read_sensors_nodes/read_BerryImu_node.py"
    "/home/karthi/ros2_ws/src/hexapod_pkg/hexapod_pkg/read_sensors_nodes/read_ir_node.py"
    "/home/karthi/ros2_ws/src/hexapod_pkg/hexapod_pkg/read_sensors_nodes/read_ultrasonic_node.py"
    "/home/karthi/ros2_ws/src/hexapod_pkg/hexapod_pkg/auto_balance_nodes/balance_controller.py"
    )
endif()

if(CMAKE_INSTALL_COMPONENT STREQUAL "Unspecified" OR NOT CMAKE_INSTALL_COMPONENT)
  file(INSTALL DESTINATION "${CMAKE_INSTALL_PREFIX}/share/ament_index/resource_index/package_run_dependencies" TYPE FILE FILES "/home/karthi/ros2_ws/build/hexapod_pkg/ament_cmake_index/share/ament_index/resource_index/package_run_dependencies/hexapod_pkg")
endif()

if(CMAKE_INSTALL_COMPONENT STREQUAL "Unspecified" OR NOT CMAKE_INSTALL_COMPONENT)
  file(INSTALL DESTINATION "${CMAKE_INSTALL_PREFIX}/share/ament_index/resource_index/parent_prefix_path" TYPE FILE FILES "/home/karthi/ros2_ws/build/hexapod_pkg/ament_cmake_index/share/ament_index/resource_index/parent_prefix_path/hexapod_pkg")
endif()

if(CMAKE_INSTALL_COMPONENT STREQUAL "Unspecified" OR NOT CMAKE_INSTALL_COMPONENT)
  file(INSTALL DESTINATION "${CMAKE_INSTALL_PREFIX}/share/hexapod_pkg/environment" TYPE FILE FILES "/opt/ros/jazzy/share/ament_cmake_core/cmake/environment_hooks/environment/ament_prefix_path.sh")
endif()

if(CMAKE_INSTALL_COMPONENT STREQUAL "Unspecified" OR NOT CMAKE_INSTALL_COMPONENT)
  file(INSTALL DESTINATION "${CMAKE_INSTALL_PREFIX}/share/hexapod_pkg/environment" TYPE FILE FILES "/home/karthi/ros2_ws/build/hexapod_pkg/ament_cmake_environment_hooks/ament_prefix_path.dsv")
endif()

if(CMAKE_INSTALL_COMPONENT STREQUAL "Unspecified" OR NOT CMAKE_INSTALL_COMPONENT)
  file(INSTALL DESTINATION "${CMAKE_INSTALL_PREFIX}/share/hexapod_pkg/environment" TYPE FILE FILES "/opt/ros/jazzy/share/ament_cmake_core/cmake/environment_hooks/environment/path.sh")
endif()

if(CMAKE_INSTALL_COMPONENT STREQUAL "Unspecified" OR NOT CMAKE_INSTALL_COMPONENT)
  file(INSTALL DESTINATION "${CMAKE_INSTALL_PREFIX}/share/hexapod_pkg/environment" TYPE FILE FILES "/home/karthi/ros2_ws/build/hexapod_pkg/ament_cmake_environment_hooks/path.dsv")
endif()

if(CMAKE_INSTALL_COMPONENT STREQUAL "Unspecified" OR NOT CMAKE_INSTALL_COMPONENT)
  file(INSTALL DESTINATION "${CMAKE_INSTALL_PREFIX}/share/hexapod_pkg" TYPE FILE FILES "/home/karthi/ros2_ws/build/hexapod_pkg/ament_cmake_environment_hooks/local_setup.bash")
endif()

if(CMAKE_INSTALL_COMPONENT STREQUAL "Unspecified" OR NOT CMAKE_INSTALL_COMPONENT)
  file(INSTALL DESTINATION "${CMAKE_INSTALL_PREFIX}/share/hexapod_pkg" TYPE FILE FILES "/home/karthi/ros2_ws/build/hexapod_pkg/ament_cmake_environment_hooks/local_setup.sh")
endif()

if(CMAKE_INSTALL_COMPONENT STREQUAL "Unspecified" OR NOT CMAKE_INSTALL_COMPONENT)
  file(INSTALL DESTINATION "${CMAKE_INSTALL_PREFIX}/share/hexapod_pkg" TYPE FILE FILES "/home/karthi/ros2_ws/build/hexapod_pkg/ament_cmake_environment_hooks/local_setup.zsh")
endif()

if(CMAKE_INSTALL_COMPONENT STREQUAL "Unspecified" OR NOT CMAKE_INSTALL_COMPONENT)
  file(INSTALL DESTINATION "${CMAKE_INSTALL_PREFIX}/share/hexapod_pkg" TYPE FILE FILES "/home/karthi/ros2_ws/build/hexapod_pkg/ament_cmake_environment_hooks/local_setup.dsv")
endif()

if(CMAKE_INSTALL_COMPONENT STREQUAL "Unspecified" OR NOT CMAKE_INSTALL_COMPONENT)
  file(INSTALL DESTINATION "${CMAKE_INSTALL_PREFIX}/share/hexapod_pkg" TYPE FILE FILES "/home/karthi/ros2_ws/build/hexapod_pkg/ament_cmake_environment_hooks/package.dsv")
endif()

if(CMAKE_INSTALL_COMPONENT STREQUAL "Unspecified" OR NOT CMAKE_INSTALL_COMPONENT)
  file(INSTALL DESTINATION "${CMAKE_INSTALL_PREFIX}/share/ament_index/resource_index/packages" TYPE FILE FILES "/home/karthi/ros2_ws/build/hexapod_pkg/ament_cmake_index/share/ament_index/resource_index/packages/hexapod_pkg")
endif()

if(CMAKE_INSTALL_COMPONENT STREQUAL "Unspecified" OR NOT CMAKE_INSTALL_COMPONENT)
  file(INSTALL DESTINATION "${CMAKE_INSTALL_PREFIX}/share/hexapod_pkg/cmake" TYPE FILE FILES
    "/home/karthi/ros2_ws/build/hexapod_pkg/ament_cmake_core/hexapod_pkgConfig.cmake"
    "/home/karthi/ros2_ws/build/hexapod_pkg/ament_cmake_core/hexapod_pkgConfig-version.cmake"
    )
endif()

if(CMAKE_INSTALL_COMPONENT STREQUAL "Unspecified" OR NOT CMAKE_INSTALL_COMPONENT)
  file(INSTALL DESTINATION "${CMAKE_INSTALL_PREFIX}/share/hexapod_pkg" TYPE FILE FILES "/home/karthi/ros2_ws/src/hexapod_pkg/package.xml")
endif()

if(CMAKE_INSTALL_COMPONENT)
  set(CMAKE_INSTALL_MANIFEST "install_manifest_${CMAKE_INSTALL_COMPONENT}.txt")
else()
  set(CMAKE_INSTALL_MANIFEST "install_manifest.txt")
endif()

string(REPLACE ";" "\n" CMAKE_INSTALL_MANIFEST_CONTENT
       "${CMAKE_INSTALL_MANIFEST_FILES}")
file(WRITE "/home/karthi/ros2_ws/build/hexapod_pkg/${CMAKE_INSTALL_MANIFEST}"
     "${CMAKE_INSTALL_MANIFEST_CONTENT}")
