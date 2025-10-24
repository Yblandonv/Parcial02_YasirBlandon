## Situación actual:

El microservicio funciona de forma independiente:

- Recibe un numero
  
- Calcula su factorial
  
- Devuelve el resultado en JSON 


## Objetivo:

En el caso que queramos que se comunique con otro servicio que se encargue de guardar el historial de calculos en una base de datos externa, se tendrian que hacer ciertos cambios en el diseño.

## Cambios en el diseño:

### 1. Separación de responsabilidades

- El servicio A (el original que implementé) seguira haciendo el calculo y entregando el JSON
  
- El servicio B (el nuevo) seria el responsable de guardar los datos en una base de datos (por ejemplo MongoDB, MySQL, PostgreSQL, etc)

Esto con la intención de mantener el principio de bajo acoplamiento entre los microservicios.

### 2. Comunicación entre microservicios

El servicio A despues de calcular el factorial, haria una peticion HTTP(POST) al servicio B para enviarle los datos a guardar.

**ejemplo:** 

```python
import requests

@app.route('/numero/<int:n>', methods=['GET'])
def procesar_numero(n):
    factorial = calcular_factorial(n)
    etiqueta = "par" if n % 2 == 0 else "impar"

    datos = {
        "numero_recibido": n,
        "factorial": factorial,
        "etiqueta": etiqueta
    }

    # Enviar los datos al microservicio del historial
    requests.post("http://historial-service:5000/guardar", json=datos)

    return jsonify(datos)
```

### 3. Servicio B (historial)

el nuevo servicio tendría su propia API, por ejemplo: 

```python
@app.route('/guardar', methods=['POST'])
def guardar():
    data = request.get_json()
    # Guardar en base de datos
    historial.insert_one(data)
    return jsonify({"mensaje": "Guardado con éxito"})
```

### 4. Infraestructura

Ambos microservicios podrian ejecutarse:

- en contenedores separados de docker
  
- comunicandose por una red interna
  
- con una base de datos conectada solo al servicio B

## En conclusion:

Si el microservicio tuviera que comunicarse con otro servicio que almacena el historial de calculos, el diseño se modificaria para incluir dos microservicios independientes: uno encargado del calculo y otro responsable de guardar los resultados. El primero seguiria recibiendo un numero, calculando su factorial y devolviendo el JSON, pero ademas enviaria estos datos mediante una peticion HTTP al segundo servicio que gestionaria el almacenamiento en la base de datos

---

## Forma de probar el microservicio:

Ejecutar el proyecto de la siguiente forma:

```bash
python app.py
```

Abrir el navegador y ejecutar (modificar numero si se prefiere):

```bash
http://127.0.0.1:5000/numero/5
```
