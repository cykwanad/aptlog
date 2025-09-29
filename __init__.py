from .style import formatter
from loguru import logger

colors = dict(critical = "\x1b[38;5;196m" , 
                 error = "\x1b[38;5;160m" , 
               warning = "\x1b[38;5;214m" , 
               success = "\x1b[38;5;112m" , 
                  info = "\x1b[38;5;105m" , 
                 debug = "\x1b[38;5;141m" , 
                 trace = "\x1b[38;5;219m" , 
              ); reset = "\x1b[0m" 

def level(rank):
    color = colors.get(rank.name.lower())
    if color != None: return color + str(f'{rank.name.capitalize():<8}') + reset
    else: return rank.name.capitalize()

logger.remove(0)
import functools

formatted = functools.partial(formatter, colors = level)
add = functools.partial(logger.add, format = formatted)

__all__ = [ 'add' ]