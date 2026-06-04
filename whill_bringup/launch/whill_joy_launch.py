from launch import LaunchDescription
from launch.substitutions import PathJoinSubstitution
from launch_ros.substitutions import FindPackageShare
from launch_ros.actions import Node

def generate_launch_description():
    # パラメータファイルのパス
    whill_params = PathJoinSubstitution([
        FindPackageShare('whill_bringup'),
        'config',
        'params.yaml'
    ])

return LaunchDescription([
    # --- WHILL ドライバ ---
    Node(
        package='whill_driver',
        executable='whill',
        name='whill',
        output='none',
        parameters=[whill_params],
    ),

    # --- ジョイスティック入力 ---
    Node(
        package='joy_linux',
        executable='joy_linux_node',
        name='joy_linux_node',
        output='none',                                                                           
     ),

     # --- モーションディシジョン ---
    Node(
        package='motion_decision',                                 
        executable='motion_decision',                                             
        name='motion_decision',
        output='screen',           
    ),

    # --- オドメトリ生成ノード ---
    Node(
        package='whill_odom_from_state', 
        executable='whill_odom_from_state',                                
        name='whill_odom_from_state',                                   
        output='none',                             
    ),
])
