import pygame, sys, pymunk, math

def bounce_off_walls(apples, screen_width, screen_height):
    for apple in apples:
        x, y = apple.body.position
        vx, vy = apple.body.velocity

        if x <= 0 or x >= screen_width:
            apple.body.velocity = (-vx, vy) 

        if y <= 0 or y >= screen_height:
            apple.body.velocity = (vx, -vy)
def apply_gravity(apples):
    for i, apple1 in enumerate(apples):
        for j, apple2 in enumerate(apples):
            if i >= j:
                continue
            dx = apple2.body.position.x - apple1.body.position.x
            dy = apple2.body.position.y - apple1.body.position.y
            r_squared = dx**2 + dy**2
            if r_squared == 0:
                continue  
            softening = (apple1.radius+apple2.radius)/2
            max_distance = softening * 4
            a1,a2 = apple1.body.velocity
            speed1 = math.sqrt(a1**2+a2**2)
            a3,a4 = apple2.body.velocity
            speed2 = math.sqrt(a3**2+a4**2)
            speed = math.sqrt(speed1+speed2)
            r = math.sqrt(r_squared)
            if r < softening:
                
                force = G * apple1.body.mass * apple2.body.mass / ((r_squared + softening**3))
            elif r > max_distance*2:
                force =  speed*G * apple1.body.mass * apple2.body.mass / (r_squared)
            elif r > max_distance:
                force =  speed/5*G * apple1.body.mass * apple2.body.mass / (r_squared)
            else:
                force =  G * apple1.body.mass * apple2.body.mass / (r_squared)
            
            
            fx = force * dx / r 
            fy = force * dy / r 
            apple1.body.apply_force_at_local_point((fx, fy), (0,0))
            apple2.body.apply_force_at_local_point((-fx, -fy), (0,0))

def apply_velocity(apples):
    for i, apple1 in enumerate(apples):
        for j, apple2 in enumerate(apples):
            if i >= j:
                continue
            softening = (apple1.radius + apple2.radius)/2
            close_distance = (apple1.radius + apple2.radius)
            
            dx = apple2.body.position.x - apple1.body.position.x
            dy = apple2.body.position.y - apple1.body.position.y
            r = math.sqrt(dx**2 + dy**2)
            if r < close_distance:
                v = math.sqrt(G * apple2.body.mass / r+softening*100)
            else:
                v=math.sqrt(G * apple2.body.mass / r*10)
            ux = -dy / r 
            uy = dx / r 

    
            apple1.body.angular_velocity= (ux * v, uy * v)
            
            
            

def create_apple(space,pos,mass,radius,target=None,):
    
    body = pymunk.Body(mass,1,body_type = pymunk.Body.DYNAMIC)
    body.position = pos
    shape = pymunk.Circle(body,radius)
    shape.sensor = True
    
    space.add(body,shape)
    if target:
        dx = target.body.position.x - body.position.x
        dy = target.body.position.y - body.position.y
        r = math.sqrt(dx**2 + dy**2)
        softening = (radius+target.radius)/2
        close_distance = softening * 2
        if r < close_distance:
            v = math.sqrt(G * target.body.mass / r+softening*100)
        else:
            v = math.sqrt(G * target.body.mass / r)
        
        ux = -dy / r
        uy = dx / r
    
        body.velocity = (ux * v, uy * v)  
        
    return shape
    

def draw_apples(apples):
    for apple in apples:
        pygame.draw.circle(screen,(255,255,255),(int(apple.body.position.x),int(apple.body.position.y)),apple.radius)

def static_ball(space):
    body = pymunk.Body(body_type = pymunk.Body.STATIC)
    body.position = (500,500)
    shape = pymunk.Circle(body,50)
    space.add(body,shape)
    return shape

def draw_static_ball(balls):
    for ball in balls:
        pygame.draw.circle(screen,(255,255,255),(int(ball.body.position.x),int(ball.body.position.y)),50)
pygame.init()
clock = pygame.time.Clock()
screen = pygame.display.set_mode((800,800))
space = pymunk.Space()
space.gravity = (0,0)
apples = []
balls = []
G = 6.674e-2

base_font = pygame.font.Font(None,32)
input_rect = pygame.Rect(660,704,140,32)
input_rect2 = pygame.Rect(660,768,140,32)
color_active = pygame.Color('lightskyblue3')
color_passive = pygame.Color('gray15')
color = color_passive
active1 = False
active2 = False
user_text = ''
user_text2 = ''
space.damping = 0.99


while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        if event.type == pygame.MOUSEBUTTONDOWN:
            if input_rect.collidepoint(event.pos):
                active1 = True
                active2 = False
                
            elif input_rect2.collidepoint(event.pos):
                active2 = True
                active1 = False
                
            else:
                active = False
                if len(apples) != 0:
                    apples.append(create_apple(space,event.pos,eval(user_text),eval(user_text2)/1e3,apples[0]))
                
                else:
                    apples.append(create_apple(space,event.pos,eval(user_text),eval(user_text2)/1e3))
        if event.type == pygame.KEYDOWN:
                    if active1 == True:
                        if event.key == pygame.K_BACKSPACE:
                            user_text = user_text[:-1]
                        else:
                            user_text += event.unicode
        if event.type == pygame.KEYDOWN:
                    if active2 == True:
                        if event.key == pygame.K_BACKSPACE:
                            user_text2 = user_text2[:-1]
                        else:
                            user_text2 += event.unicode
        
        if active1:
            color1 = color_active
        else:
            color1 = color_passive
        if active2:
            color2 = color_active
        else:
            color2 = color_passive
            
            
            
        


    screen.fill((0,0,0))
    pygame.draw.rect(screen,color,input_rect,2)
    text_surface = base_font.render(user_text,True,(255,255,255))
    screen.blit(text_surface,input_rect)
    pygame.draw.rect(screen,color,input_rect2,2)
    text_surface2 = base_font.render(user_text2,True,(255,255,255))
    screen.blit(text_surface2,input_rect2)
    text_surface3 = base_font.render("Insert mass",True,(255,255,255))
    screen.blit(text_surface3,(660,672))
    text_surface4 = base_font.render("Insert radius",True,(255,255,255))
    screen.blit(text_surface4,(660,736))
    apply_gravity(apples)
    bounce_off_walls(apples,800,800)
    draw_apples(apples)
    draw_static_ball(balls)
    space.step(1/240)
    pygame.display.update()
    clock.tick(120)
