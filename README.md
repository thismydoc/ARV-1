# ARV-1
Autonomous Robotic Vehicle 1 

## 📌 Features  
- Line following
- Obstacle avoidance using ultrasonic sensors  

## 🛠️ Hardware  
- **MCU**: Raspberry Pi 4 Model B
- **Sensors**: 3 x HC-SR04, camera
- **Actuators**: 4x DC motors + L298N driver
- 
## 🍓 Raspberry Pi Setup  
1. Flash Raspberry Pi OS Lite to SD card.  
2. Enable SSH/I2C/SPI via `raspi-config`.
   
## 💻 Software  
- Firmware: Arduino C++  
- Dependencies: `Arduino IDE`

## 📸 Media  
![Demo GIF](docs/media/demo.gif)  

## 🔧 Setup  
1. Clone the repo:  
   ```bash  
   git clone https://github.com/thismydoc/ARV-1.git

### Future applications
- **Dockerize**: Use `Dockerfile` to containerize dependencies.  
- **MQTT**: Add `paho-mqtt` for IoT remote monitoring.  
- **ROS2 Nodes**: Split into `pubsub/` and `launch/` directories.  

Need help with ROS or real-time motor control? Let me know! 🚀
   
