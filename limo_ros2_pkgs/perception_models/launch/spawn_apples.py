import launch
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch_ros.actions import Node
import os

def generate_launch_description():
    # Declare launch arguments for model path and spawn position
    models_dir = get_package_share_directory('deepmind_bot_gazebo') + '/models'
    banana_model_path = os.path.join(models_dir, 'banana', 'model.sdf')
    #hammer_model_path = os.path.join(models_dir, 'hammer', 'model.sdf')
    apple_model_path = os.path.join(models_dir, 'apple', 'model.sdf')

    bench_height = 0.42

    apple1_position = [0.0, -6.0, bench_height] 
    apple2_position = [0.1, -5.8, bench_height] 
    apple3_position = [-0.1, -5.6, bench_height] 
    apple4_position = [0.0, -5.5, bench_height] 

    # Spawn ROBOT Set Gazebo
    spawn_apple1 = Node(
            package='gazebo_ros',
            executable='spawn_entity.py',
            name='spawn_entity',
            arguments=['-entity', 'apple1', '-file', apple_model_path, '-x', str(apple1_position[0]), '-y', str(apple1_position[1]), '-z', str(apple1_position[2])],
            output='screen'
        )
    spawn_apple2 = Node(
            package='gazebo_ros',
            executable='spawn_entity.py',
            name='spawn_entity',
            arguments=['-entity', 'apple2', '-file', apple_model_path, '-x', str(apple2_position[0]), '-y', str(apple2_position[1]), '-z', str(apple2_position[2])],
            output='screen'
        )
    spawn_apple3 = Node(
            package='gazebo_ros',
            executable='spawn_entity.py',
            name='spawn_entity',
            arguments=['-entity', 'apple3', '-file', apple_model_path, '-x', str(apple3_position[0]), '-y', str(apple3_position[1]), '-z', str(apple3_position[2])],
            output='screen'
        )
    spawn_apple4 = Node(
            package='gazebo_ros',
            executable='spawn_entity.py',
            name='spawn_entity',
            arguments=['-entity', 'apple4', '-file', apple_model_path, '-x', str(apple4_position[0]), '-y', str(apple4_position[1]), '-z', str(apple4_position[2])],
            output='screen'
        )
    # create and return launch description object
    return LaunchDescription(
        [
            spawn_apple1,
            spawn_apple2,
            spawn_apple3,
            spawn_apple4,
        ]
    )