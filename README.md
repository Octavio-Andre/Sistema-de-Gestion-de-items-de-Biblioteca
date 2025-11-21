# 📚 Sistema de Gestión de Ítems de Biblioteca

## Descripción

Sistema de gestión simplificado para ítems de biblioteca que demuestra la implementación práctica de tres patrones de diseño fundamentales: **Creacional (Factory Method)**, **Estructural (Decorator)** y **de Comportamiento (Strategy)**.

El sistema permite crear, gestionar y decorar diferentes tipos de ítems bibliográficos (Libros, Revistas y Tesis) con funcionalidades adicionales, además de calcular multas por retraso según estrategias específicas para cada tipo.

---

## Tecnologías Utilizadas

- **Lenguaje**: Python 2.7.18
- **Dependencias**: Ninguna (solo biblioteca estándar de Python)
- **Interfaz**: Terminal/Consola
- **Codificación**: UTF-8

---

## Estructura del Proyecto

```
Gestion-Items-Biblioteca/
│
├── main.py              # Punto de entrada y menú interactivo del sistema
├── items.py             # Clases base: Item, Libro, Revista, Tesis
├── fabrica.py           # Patrón Factory Method: FabricaItems
├── decoradores.py       # Patrón Decorator: DecoradorReservable, DecoradorDigital
├── estrategias.py       # Patrón Strategy: Estrategias de cálculo de multas
├── prueba_sistema.py    # Script de pruebas automáticas de los patrones
└── README.md            # Documentación técnica
```

### Descripción de Módulos

| Archivo             | Propósito                                  | Clases Principales                                                                           |
| ------------------- | ------------------------------------------ | -------------------------------------------------------------------------------------------- |
| `items.py`          | Define la jerarquía de ítems de biblioteca | `Item`, `Libro`, `Revista`, `Tesis`                                                          |
| `fabrica.py`        | Centraliza la creación de ítems            | `FabricaItems`                                                                               |
| `decoradores.py`    | Agrega funcionalidades dinámicamente       | `DecoradorReservable`, `DecoradorDigital`                                                    |
| `estrategias.py`    | Define algoritmos de cálculo de multas     | `EstrategiaMultaLibro`, `EstrategiaMultaRevista`, `EstrategiaMultaTesis`, `CalculadorMultas` |
| `main.py`           | Orquesta el sistema y maneja interacción   | `SistemaBiblioteca`                                                                          |
| `prueba_sistema.py` | Demuestra los patrones automáticamente     | Scripts de prueba para Factory, Decorator y Strategy                                         |

---

## Patrones de Diseño Implementados

### 1. 🏭 Patrón Creacional: Factory Method

**Ubicación**: `fabrica.py`

**Clase Principal**: `FabricaItems`

**Propósito**:
Centralizar y encapsular la lógica de creación de diferentes tipos de ítems bibliográficos. El patrón Factory Method permite crear objetos sin especificar la clase exacta del objeto que se creará, delegando la responsabilidad de instanciación a métodos especializados.

**Implementación**:

```python
class FabricaItems:
    def crear_item(self, tipo_item, datos)
    def _crear_libro(self, datos)
    def _crear_revista(self, datos)
    def _crear_tesis(self, datos)
```

**Beneficios**:

- Elimina dependencias directas de clases concretas
- Facilita la extensión del sistema con nuevos tipos de ítems
- Centraliza la lógica de validación y creación
- Desacopla el código cliente de las implementaciones específicas

**Cómo verlo en acción**:

1. Ejecute el programa y seleccione la opción `1. Crear nuevo ítem`
2. El sistema utilizará la fábrica para crear el tipo correcto según su elección
3. Observe cómo el mismo método `crear_item()` maneja diferentes tipos
4. Intente crear un Libro, luego una Revista y finalmente una Tesis

**Código relevante**:

```python
# En main.py, línea ~64
item = self.fabrica.crear_item(tipo_item, datos)
```

---

### 2. 🎨 Patrón Estructural: Decorator

**Ubicación**: `decoradores.py`

**Clases Principales**:

- `DecoradorItem` (clase base abstracta)
- `DecoradorReservable` (decorador concreto)
- `DecoradorDigital` (decorador concreto)

**Propósito**:
Agregar responsabilidades y funcionalidades adicionales a objetos de manera dinámica y transparente, sin modificar su estructura original. Permite extender el comportamiento de ítems individuales en tiempo de ejecución.

**Implementación**:

```python
class DecoradorItem:
    def __init__(self, item_decorado)

class DecoradorReservable(DecoradorItem):
    # Agrega funcionalidad de reserva

class DecoradorDigital(DecoradorItem):
    # Agrega información de versión digital
```

**Beneficios**:

- Extiende funcionalidad sin modificar clases originales (Open/Closed Principle)
- Permite composición flexible de características
- Mantiene la interfaz consistente con los objetos decorados
- Evita explosión de subclases para cada combinación de características

**Cómo verlo en acción**:

1. Primero cree un ítem usando la opción `1`
2. Liste los ítems con la opción `2` para ver su información básica
3. Seleccione la opción `3. Decorar ítem`
4. Elija un ítem y agrégele funcionalidad (Reservable o Digital)
5. Liste nuevamente con la opción `2` y observe cómo el ítem ahora muestra información adicional
6. Puede decorar el mismo ítem múltiples veces aplicando decoradores en cadena

**Código relevante**:

```python
# En main.py, línea ~107
item_decorado = DecoradorReservable(
    self.items_registrados[indice],
    usuario,
    fecha
)
self.items_registrados[indice] = item_decorado
```

---

### 3. 🎯 Patrón de Comportamiento: Strategy

**Ubicación**: `estrategias.py`

**Clases Principales**:

- `EstrategiaMulta` (interfaz abstracta)
- `EstrategiaMultaLibro` (estrategia concreta: $2 por día)
- `EstrategiaMultaRevista` (estrategia concreta: $1 por día + $3 por semana)
- `EstrategiaMultaTesis` (estrategia concreta: $5 por día, mínimo $10)
- `CalculadorMultas` (contexto)

**Propósito**:
Define una familia de algoritmos (cálculo de multas), encapsula cada uno y los hace intercambiables. El patrón Strategy permite que el algoritmo varíe independientemente de los clientes que lo utilizan.

**Implementación**:

```python
class EstrategiaMulta:
    def calcular_multa(self, dias_retraso)

class EstrategiaMultaLibro(EstrategiaMulta):
    # Algoritmo específico para libros

class CalculadorMultas:
    # Contexto que usa las estrategias
```

**Beneficios**:

- Elimina condicionales complejos (if/else) para seleccionar algoritmos
- Facilita agregar nuevas estrategias sin modificar código existente
- Permite cambiar algoritmos en tiempo de ejecución
- Encapsula la lógica de cada algoritmo en clases separadas

**Cómo verlo en acción**:

1. Seleccione la opción `5. Ver tarifas de multas` para conocer las diferentes estrategias
2. Observe cómo cada tipo de ítem tiene su propia lógica de cálculo:
   - **Libros**: Tarifa plana por día
   - **Revistas**: Tarifa por día + penalización por semana
   - **Tesis**: Tarifa alta con multa mínima
3. Use la opción `4. Calcular multa por retraso`
4. Pruebe calcular multas para diferentes tipos con los mismos días de retraso
5. Compare los resultados y observe cómo cada estrategia aplica su algoritmo único

**Código relevante**:

```python
# En estrategias.py, línea ~71
def calcular_multa_para_item(self, tipo_item, dias_retraso):
    estrategia = self.estrategias[tipo_normalizado]
    return estrategia.calcular_multa(dias_retraso)
```

---

## Instrucciones de Ejecución

### Requisitos Previos

- Python 2.7.x instalado
- Terminal/Consola

### Pasos para Ejecutar

1. **Abrir terminal en el directorio del proyecto**:

   ```bash
   cd Gestion-Items-Biblioteca
   ```

2. **Opción A - Ejecutar el programa interactivo**:

   ```bash
   py main.py
   ```

   O alternativamente:

   ```bash
   python main.py
   ```

3. **Opción B - Ejecutar pruebas automáticas** (recomendado para demostración):

   ```bash
   py prueba_sistema.py
   ```

   Este script ejecutará automáticamente ejemplos de los tres patrones y mostrará los resultados.

4. **Seleccione una opción** (solo en modo interactivo): ingrese el número correspondiente y presione Enter.

5. **Interactuar con el menú**:
   El sistema mostrará un menú con las siguientes opciones:

   ```
   ==================================================
     SISTEMA DE GESTION DE ITEMS DE BIBLIOTECA
   ==================================================
   1. Crear nuevo item
   2. Listar todos los items
   3. Decorar item (agregar funcionalidad)
   4. Calcular multa por retraso
   5. Ver tarifas de multas
   6. Salir
   ==================================================
   ```

6. **Seleccione una opción** ingresando el número correspondiente y presionando Enter.

---

## Casos de Uso Demostrados

### Caso 1: Crear y Gestionar Ítems (Factory Method)

**Flujo**:

1. Opción `1` → Crear nuevo ítem
2. Seleccionar tipo: `libro`
3. Ingresar datos:
   - Título: "Cien Años de Soledad"
   - Autor: "Gabriel García Márquez"
   - Año: 1967
   - ISBN: "978-3-16-148410-0"
   - Páginas: 496
4. Opción `2` → Ver el ítem creado

**Patrón demostrado**: Factory Method crea el objeto Libro sin que el código cliente conozca los detalles de construcción.

---

### Caso 2: Decorar Ítems con Funcionalidades (Decorator)

**Flujo**:

1. Crear un ítem (Caso 1)
2. Opción `3` → Decorar ítem
3. Seleccionar el ítem creado (índice 0)
4. Elegir decoración: `1` (Reservable)
5. Ingresar:
   - Usuario: "Juan Pérez"
   - Fecha: "2025-11-19"
6. Opción `2` → Ver cómo el ítem ahora incluye información de reserva

**Patrón demostrado**: Decorator agrega funcionalidad de reserva sin modificar la clase Libro original.

**Extensión**: Puede aplicar `DecoradorDigital` al mismo ítem para agregar información de versión digital, demostrando composición de decoradores.

---

### Caso 3: Calcular Multas con Diferentes Estrategias (Strategy)

**Flujo**:

1. Opción `5` → Ver tarifas de multas (conocer las estrategias)
2. Opción `4` → Calcular multa
3. Tipo: `libro`, Días: 10
   - Resultado: $20.00 (10 días × $2)
4. Opción `4` nuevamente
5. Tipo: `revista`, Días: 10
   - Resultado: $13.00 (10 días × $1 + 1 semana × $3)
6. Opción `4` nuevamente
7. Tipo: `tesis`, Días: 1
   - Resultado: $10.00 (mínimo aplicado)

**Patrón demostrado**: Strategy aplica diferentes algoritmos de cálculo según el tipo de ítem, sin usar condicionales en el código cliente.

---

## Ejemplo de Sesión Completa

```
$ py main.py

==================================================
  SISTEMA DE GESTION DE ITEMS DE BIBLIOTECA
==================================================
1. Crear nuevo item
2. Listar todos los items
3. Decorar item (agregar funcionalidad)
4. Calcular multa por retraso
5. Ver tarifas de multas
6. Salir
==================================================

Seleccione una opcion: 1

--- CREAR NUEVO ITEM ---
Tipos disponibles: libro, revista, tesis
Tipo de item: libro
Titulo: El Principito
Autor: Antoine de Saint-Exupery
Anio de publicacion: 1943
ISBN: 978-0-15-601219-5
Numero de paginas: 96

[OK] Item creado exitosamente

[... continua con mas operaciones ...]
```

---

## Características Técnicas

### Principios de Diseño Aplicados

- **SOLID**:

  - **S**RP: Cada clase tiene una responsabilidad única
  - **O**CP: Abierto para extensión, cerrado para modificación (Decorator, Strategy)
  - **L**SP: Los decoradores pueden sustituir a los ítems originales
  - **I**SP: Interfaces específicas y cohesivas
  - **D**IP: Dependencia de abstracciones (clases abstractas)

- **Clean Code**:
  - Nombres descriptivos en español
  - Métodos cortos y enfocados
  - Sin comentarios innecesarios (código autodocumentado)
  - Consistencia en nomenclatura

### Extensibilidad

El sistema es fácilmente extensible:

1. **Nuevos tipos de ítems**: Agregar clase en `items.py` y método en `fabrica.py`
2. **Nuevos decoradores**: Crear clase heredando de `DecoradorItem`
3. **Nuevas estrategias**: Crear clase heredando de `EstrategiaMulta` y registrar en `CalculadorMultas`

---

## Notas Adicionales

- El sistema utiliza Python 2.7 para compatibilidad con entornos legacy
- Codificación UTF-8 configurada internamente, pero la interfaz de usuario evita tildes para compatibilidad con terminales de Windows
- No requiere instalación de dependencias externas
- Toda la interacción es por terminal sin interfaz gráfica
- Los datos se mantienen en memoria durante la ejecución (no hay persistencia)
- Las clases internas y la lógica del sistema sí utilizan nombres completos en español con tildes

---

## Autor

Proyecto desarrollado como demostración de patrones de diseño en arquitectura de software.

**Fecha**: Noviembre 2025

---

## Licencia

Código de uso educativo.
