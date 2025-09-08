# -*- coding: utf-8 -*-
from django.http import HttpResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_POST
from .door_controller import DoorController
from .gpio_manager import GPIOManager

gpio_manager = GPIOManager()
door_controller = DoorController(gpio_manager)

@csrf_exempt
@require_POST
def control(request):
    face = request.POST.get('face')
    
    if face == 'mohamed'or face == 'Mohamed':
        door_controller.open_door()
    else:
        door_controller.open_door_by_card()
    
    return HttpResponse("OK")

def cleanup_gpio():
    gpio_manager.cleanup()

# register cleanup function to be called on exit
import atexit
atexit.register(cleanup_gpio)