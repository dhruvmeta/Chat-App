import os
from channels.routing import ProtocolTypeRouter, URLRouter 
from django.urls import path
from myapp.consumers import  *
from django.core.asgi import get_asgi_application
from channels.auth import AuthMiddlewareStack


os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'Chat.settings')

application = get_asgi_application()

websocket_urlpatterns =  [path("ws/messages/<str:room_name>/", ChatConsumer.as_asgi())]

application = ProtocolTypeRouter({
    "http": get_asgi_application(),
    "websocket": AuthMiddlewareStack(URLRouter(websocket_urlpatterns),)
})





#-------------------------------------------------------------------------------#

# import os
# from django.core.asgi import get_asgi_application
# from channels.routing import ProtocolTypeRouter, URLRouter
# from django.urls import path
# from myapp.consumers import  AsyncChatConsumer

# os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'Chat.settings')

# application = get_asgi_application()


# websocket_urlpatterns = [
#     # path("ws/test/<str:group>/", ChatConsumer.as_asgi()),
#     path("ws/async/", AsyncChatConsumer.as_asgi()),
  
# ]


# application = ProtocolTypeRouter({
#     "http": application,
#     "websocket": URLRouter(websocket_urlpatterns),
# })

