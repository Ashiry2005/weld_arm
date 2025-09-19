from setuptools import find_packages, setup
import os 
from glob import glob 

package_name = 'weld_arm'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),

        # Install launch files
        (os.path.join('share', package_name, 'launch'), glob('launch/*.launch.py')),

        # Install description files (xacro/urdf)
        (os.path.join('share', package_name, 'description'), glob('description/*')),

        # Install urdf (if you separate xacro/urdf files here)
        (os.path.join('share', package_name, 'urdf'), glob('urdf/*')),

        # Install meshes (STL/DAE files)
        (os.path.join('share', package_name, 'meshes'), glob('meshes/*')),

        # Install config (YAML, RViz configs, etc.)
        (os.path.join('share', package_name, 'config'), glob('config/*')),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='spidey',
    maintainer_email='Aelashiry2000@gmail.com',
    description='Welding robot arm description and launch package',
    license='Apache-2.0',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
        ],
    },
)
