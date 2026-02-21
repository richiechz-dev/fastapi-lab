# Ejemplo de un logg
#   Creamos la clase Logger
from fastapi import APIRouter, Depends

router = APIRouter()

# Creamos nuestra clase Logger para simular un mensaje de registro
class Logger:
    def log(self, message: str):
        print(f"Logging Message: {message}")

@router.get("/log/{message}")
def log_message(message: str):
    logg = Logger()
    logg.log(message)
    return message

# Una opcion mas facil es usando dependencias ya que asi evitamos repetir codigo e instanciar la clase logger cada que la necesitemos
# Creamos una depedencia que nos devuelta un objeto de la clase Logger
def get_log():
    return Logger()

@router.get("/logg/{message}")
def log_message_2(message: str, log: Logger = Depends(get_log)):
    log.log(message)    # Nos esta retornando un objeto Logger() que ahora si podemos usar con un metodo log
    return message
    

