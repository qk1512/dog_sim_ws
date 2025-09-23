cmake_minimum_required(VERSION 3.5)
project(lite3_description)

find_package(ament_cmake REQUIRED)

# Cài đặt các thư mục cần thiết
install(DIRECTORY 
        launch 
        meshes 
        urdf 
        rviz
        DESTINATION share/${PROJECT_NAME}
)

ament_package()