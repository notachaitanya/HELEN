from pynput import mouse

def mouseAction(x,y,button,isPressed):
    if not isPressed:
        return
    elif button == mouse.Button.x1 and isPressed == True:
        print("x1 pressed")
    elif button == mouse.Button.middle and isPressed == True:
        print("scroll pressed")
        
        
        
listner = mouse.Listener(on_click=mouseAction)
listner.start()
listner.join()