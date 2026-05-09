import pygame,random
pygame.init()

screen=pygame.display.set_mode((600,600))
pygame.display.set_caption("oops")

# pygame.draw.rect(screen,"red",(100,100,100,100))
class Circle():
    def __init__(self,x,y,r,c):
        self.xp=x
        self.yp=y
        self.rp=r
        self.c=c
    def display(self):
       pygame.draw.circle(screen,self.c,(self.xp,self.yp),self.rp)
       
    def grow(self):
        self.rp+=10
        self.xp-=5
        self.yp-=5
        pygame.draw.circle(screen,self.c,(self.xp,self.yp),self.rp) 
list=[]
colours=["pink","green","orange","blue","yellow"]

while True:
    for i in list: 
        i.display()
    for e in pygame.event.get():
        # print(e)
        if e.type==pygame.QUIT:
            pygame.quit()
        if e.type==pygame.MOUSEBUTTONDOWN:
            ci=Circle(275,275,50,random.choice(colours))
            list.append(ci)
        if e.type==pygame.MOUSEBUTTONUP:
            for i in list:
                i.grow()
        if e.type==pygame.MOUSEMOTION and pygame.mouse.get_pressed()[0]:
            ci=Circle(e.pos[0],e.pos[1],5,random.choice(colours))
            ci.display()   
        if e.type==pygame.MOUSEWHEEL:
            print (e.x,e.y)
        if e.type==pygame.KEYDOWN:
            screen.fill("black")
            list=[]
    pygame.display.update()
    

