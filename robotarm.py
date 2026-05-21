import pygame
import serial
import time

# 🔌 CHANGE COM PORT
ser = serial.Serial('COM19', 115200)
time.sleep(2)

pygame.init()
screen = pygame.display.set_mode((500, 500))
pygame.display.set_caption("Robotic Arm Control")

# initial angles
base = 90
shoulder = 100
elbow = 100
wrist = 100
grip = 30

auto_mode = False

running = True

while running:

    screen.fill((20,20,20))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()

    # 🎮 BASE + SHOULDER
    if keys[pygame.K_LEFT]:  base -= 2
    if keys[pygame.K_RIGHT]: base += 2
    if keys[pygame.K_UP]:    shoulder -= 2
    if keys[pygame.K_DOWN]:  shoulder += 2

    # 🔤 ELBOW + WRIST
    if keys[pygame.K_q]: elbow += 2
    if keys[pygame.K_a]: elbow -= 2

    if keys[pygame.K_w]: wrist += 2
    if keys[pygame.K_s]: wrist -= 2

    # 🖐 GRIPPER
    if keys[pygame.K_SPACE]:
        grip = 60   # safe close
    else:
        grip = 30   # open

    # 🧠 TEACH MODE
    if keys[pygame.K_r]:
        ser.write(b'R\n')
        time.sleep(0.3)

    if keys[pygame.K_t]:
        ser.write(b'T\n')
        time.sleep(0.3)

    # 🤖 AUTO MODE TOGGLE
    if keys[pygame.K_p]:
        auto_mode = not auto_mode
        time.sleep(0.4)

    if auto_mode:
        ser.write(b'A\n')
        time.sleep(3)

    # LIMITS (match Arduino)
    base = max(20,min(160,base))
    shoulder = max(30,min(150,shoulder))
    elbow = max(40,min(140,elbow))
    wrist = max(30,min(150,wrist))

    # send command
    cmd = f"J {base} {shoulder} {elbow} {wrist} {grip}\n"
    ser.write(cmd.encode())

    pygame.display.flip()
    time.sleep(0.05)

pygame.quit()