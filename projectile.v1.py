#concrete ground
#tennis ball 
#coeff. of restitution is 0.75 (roughly)

import arcade, math

width, height=1500, 800
ppm=50 #pixels per metre
title="Projectile Motion"

class ProjectileMotion(arcade.Window):
    def __init__(self, r, g, b):
        super().__init__(width, height, title)
        arcade.set_background_color((0,0,0))
        self.r=r
        self.g=g
        self.b=b
        self.radius=6
        self.x=5
        self.y=100
        self.u=10*ppm #using real world parameters so must convert to pixel logic; only applies to enterred parameters like u and ay=g
        self.θ=math.radians(60) #degrees to rads
        self.dx=self.u*math.cos(self.θ) #v_x = ucosθ
        self.dy=self.u*math.sin(self.θ) #v_y = usinθ
        self.ay=-9.81*ppm #g
        self.ax=0 #no air resistance
        self.e=0.75 #coeff of restitution


    def on_draw(self):
        self.clear()
        arcade.draw_circle_filled(self.x, self.y, 5, (self.r, self.g, self.b))

        #drawing ground
        arcade.draw_line_strip([(0, 100), (1500, 100)], arcade.color.BROWN, 5)

    def on_update(self, dt):

        self.dx+=self.ax*dt 
        self.dy+=self.ay*dt

        self.u=math.sqrt(self.dx*self.dx + self.dy*self.dy) #v(t)=sqrt(vx^2+vy^2)

        self.x+=self.dx*dt
        self.y+=self.dy*dt

        if self.y<=105:
            self.dy*=(-self.e)
            self.y=105



window=ProjectileMotion(255, 255, 255)
arcade.run()
