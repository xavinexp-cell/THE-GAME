import intrographics
import random

def press(key):
    if key == "space":
        horse.dy = -10 

def creator_timer():
    height_type = random.randint(1, 2)
    if height_type == 1:
        h = 80
        points=1
    else:
        h = 160
        points=2
        
        
    x=random.randint(1,3) 
    
    if x ==1:
        # Fences
        fence = window.rectangle(800, 390 - h, 50, h)
        fence.fill("brown")
        fence.group("fence_group")
        fence.points = points
    elif x==2:
        # Foods
        food = window.oval(800, random.randint(100, 250), 10, 20)
        food.fill("yellow")
        food.group("food_group")
    else:
        # Arrows
        arrow = window.polygon((9, 25), (6, 28), (9, 31), (3, 28), (9, 28), (3, 28))
        arrow.border(2, "blue")
        arrow.move(800, random.randint(120, 260))
        arrow.group("arrow_group")

def movement_timer():
    total=0
    horse.move(0,horse.dy)
    horse.dy=horse.dy+0.5 
    if horse.bottom >= grass.top:
        horse.dy=0
        horse.relocate(200, 280)
    elif horse.top <= window.top:
        horse.dy=horse.dy+0.5
        
    if horse.lives>0:

        for fence in window.all("fence_group"):
            fence.move(-3, 0)
            if  fence.left <= window.left:
                window.remove(fence)
            
            elif horse.overlaps(fence): #Horse Lives
                horse.lives = horse.lives-1
                if horse.lives==2:
                    window.remove(heart_1)
                elif horse.lives==1:
                    window.remove(heart_2)
                elif horse.lives==0:
                    window.remove(heart_3)       
                window.remove(fence)
                
            
            elif horse.top < fence.top and fence.right < horse.left:
                horse.count_fence = horse.count_fence+fence.points
                window.remove(fence)
                total = horse.count_food+horse.count_fence+horse.count_arrow
                score.rewrite("SCORE: " + str(total))
        
#food movement        
        for food in window.all("food_group"):
            food.move(-3, 0)
            
            if horse.overlaps(food):
                horse.count_food = horse.count_food+2
                window.remove(food)
                total = horse.count_food+horse.count_fence+horse.count_arrow
                score.rewrite("SCORE: " + str(total))
                
            elif food.left <=  window.left:
                window.remove(food)
#arrow movement            
        for arrow in window.all("arrow_group"):
            arrow.move(-3, 0)
            if arrow.left <= window.left:
                window.remove(arrow)
                horse.count_arrow=horse.count_arrow+1
                total = horse.count_food+horse.count_fence+horse.count_arrow
                score.rewrite("SCORE: " + str(total))
                
            elif horse.overlaps(arrow):
                horse.lives = horse.lives-1
                if horse.lives==2:
                    window.remove(heart_1)
                elif horse.lives==1:
                    window.remove(heart_2)
                elif horse.lives==0:
                    window.remove(heart_3) 
                window.remove(arrow)
                
                
    else:  
        total = horse.count_food+horse.count_fence+horse.count_arrow
        
        window.text(350,200, "GAME OVER!")
        window.remove(horse)

# Window Setup
window = intrographics.window(800, 400)
grass = window.rectangle(0, 390, 800, 10)
grass.fill("green")

#Horse
horse = window.image(200, 280, "horse.png")
horse.dy = 0

#counts
horse.count_food = 0
horse.count_fence = 0
horse.count_arrow = 0

#Hearts
heart_1=window.image(650, 0, "heart.png")
heart_2=window.image(700, 0, "heart.png")
heart_3=window.image(750, 0, "heart.png")

horse.lives = 3
score=window.text(0, 0, "SCORE: " + str(0))

#Timers
window.on_timer(3000, creator_timer)     
window.on_timer(30, movement_timer)      

window.on_key_press(press)
window.open("3H - Hungry Hunted Horse") 
