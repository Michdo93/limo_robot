import launch
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch_ros.actions import Node
import os

def generate_launch_description():
    # Declare launch arguments for model path and spawn position
    models_dir = get_package_share_directory('perception_models') + '/models'
    person_model_path1 = os.path.join(models_dir, 'person4', 'model.sdf')
    person_model_path2 = os.path.join(models_dir, 'person3', 'model.sdf')

    # Spawn ROBOT Set Gazebo
    spawn_person1 = Node(
            package='gazebo_ros',
            executable='spawn_entity.py',
            name='spawn_entity',
            arguments=['-entity', 'person1', '-file', person_model_path1, '-x', str(3.5), '-y', str(-3.5), '-z', str(0.0), '-Y', str(3.1416)],
            output='screen'
        )
    spawn_person2 = Node(
            package='gazebo_ros',
            executable='spawn_entity.py',
            name='spawn_entity',
            arguments=['-entity', 'person2', '-file', person_model_path2, '-x', str(6.25), '-y', str(-4.0), '-z', str(0.0) , '-Y', str(3.1416)],
            output='screen'
        )

    # create and return launch description object
    return LaunchDescription(
        [
            spawn_person1,
            spawn_person2,
        ]
    )