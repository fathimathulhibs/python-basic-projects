# -*- coding: utf-8 -*-
"""
Created on Sat Feb  7 11:59:03 2026

@author: nazyh
"""
import tkinter as tk
import pygame
import sys

# ---------------- PYGAME GAME ----------------
def run_game():
    pygame.init()
    screen = pygame.display.set_mode((400, 300))
    pygame.display.set_caption("Pygame Window")

    clock = pygame.time.Clock()
    x = 200
    y = 150
    speed = 5
    running = True

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT]:
            x -= speed
        if keys[pygame.K_RIGHT]:
            x += speed
        if keys[pygame.K_UP]:
            y -= speed
        if keys[pygame.K_DOWN]:
            y += speed

        screen.fill((0, 150, 200))
        pygame.draw.rect(screen, (0, 0, 0), (x, y, 20, 20))
        pygame.display.update()
        clock.tick(30)

    pygame.quit()

# ---------------- TKINTER WINDOW ----------------
def start_game():
    root.destroy()     # close Tkinter window
    run_game()         # start pygame game

root = tk.Tk()
root.title("Game Menu")
root.geometry("300x200")

label = tk.Label(root, text="Tkinter + Pygame Game", font=("Arial", 14))
label.pack(pady=20)

start_btn = tk.Button(root, text="Start Game", command=start_game)
start_btn.pack(pady=10)

quit_btn = tk.Button(root, text="Quit", command=sys.exit)
quit_btn.pack(pady=10)

root.mainloop()
