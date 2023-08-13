from .openstakapis import get_openstacksdk
from fastapi import BackgroundTasks

# opensdk = get_openstacksdk()
global_tasks = BackgroundTasks()