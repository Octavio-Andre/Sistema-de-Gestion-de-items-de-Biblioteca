# -*- coding: utf-8 -*-

import sys
reload(sys)
sys.setdefaultencoding('utf-8')

from fabrica import FabricaItems
from decoradores import DecoradorReservable, DecoradorDigital
from estrategias import CalculadorMultas


def prueba_factory_method():
    print("\n" + "="*60)
    print("PRUEBA 1: PATRON FACTORY METHOD")
    print("="*60)
    
    fabrica = FabricaItems()
    
    datos_libro = {
        'titulo': 'Cien Anios de Soledad',
        'autor': 'Gabriel Garcia Marquez',
        'anio_publicacion': '1967',
        'isbn': '978-3-16-148410-0',
        'numero_paginas': '496'
    }
    
    libro = fabrica.crear_item('libro', datos_libro)
    print("\n[Factory Method] Libro creado:")
    print(libro.mostrar_informacion())
    
    datos_revista = {
        'titulo': 'National Geographic',
        'autor': 'Varios',
        'anio_publicacion': '2025',
        'numero_edicion': '11',
        'mes_publicacion': 'Noviembre'
    }
    
    revista = fabrica.crear_item('revista', datos_revista)
    print("\n[Factory Method] Revista creada:")
    print(revista.mostrar_informacion())


def prueba_decorator():
    print("\n\n" + "="*60)
    print("PRUEBA 2: PATRON DECORATOR")
    print("="*60)
    
    fabrica = FabricaItems()
    
    datos_tesis = {
        'titulo': 'Inteligencia Artificial en Medicina',
        'autor': 'Maria Rodriguez',
        'anio_publicacion': '2024',
        'universidad': 'Universidad Nacional',
        'grado_academico': 'Doctorado'
    }
    
    tesis = fabrica.crear_item('tesis', datos_tesis)
    print("\n[Item Original]:")
    print(tesis.mostrar_informacion())
    
    tesis_reservada = DecoradorReservable(tesis, 'Juan Perez', '2025-11-19')
    print("\n[Item Decorado con Reservable]:")
    print(tesis_reservada.mostrar_informacion())
    
    tesis_digital = DecoradorDigital(
        tesis_reservada, 
        'https://biblioteca.edu/tesis/001.pdf',
        'PDF',
        '15.5'
    )
    print("\n[Item con Multiples Decoradores - Reservable + Digital]:")
    print(tesis_digital.mostrar_informacion())


def prueba_strategy():
    print("\n\n" + "="*60)
    print("PRUEBA 3: PATRON STRATEGY")
    print("="*60)
    
    calculador = CalculadorMultas()
    
    print("\n[Estrategias Disponibles]:")
    print(calculador.obtener_todas_las_tarifas())
    
    dias = 10
    
    print("\n[Aplicando Diferentes Estrategias con {} dias de retraso]:".format(dias))
    
    multa_libro = calculador.calcular_multa_para_item('libro', dias)
    print("\nLibro -> Multa: ${:.2f}".format(multa_libro))
    print("  (Estrategia: $2 por dia)")
    
    multa_revista = calculador.calcular_multa_para_item('revista', dias)
    print("\nRevista -> Multa: ${:.2f}".format(multa_revista))
    print("  (Estrategia: $1 por dia + $3 por semana)")
    
    multa_tesis = calculador.calcular_multa_para_item('tesis', dias)
    print("\nTesis -> Multa: ${:.2f}".format(multa_tesis))
    print("  (Estrategia: $5 por dia, minimo $10)")
    
    print("\n[Caso especial - 1 dia de retraso en Tesis]:")
    multa_tesis_1dia = calculador.calcular_multa_para_item('tesis', 1)
    print("Multa: ${:.2f} (se aplica el minimo de $10)".format(multa_tesis_1dia))


def main():
    print("\n" + "="*60)
    print("DEMOSTRACION DE PATRONES DE DISENIO")
    print("Sistema de Gestion de Items de Biblioteca")
    print("="*60)
    
    prueba_factory_method()
    prueba_decorator()
    prueba_strategy()
    
    print("\n\n" + "="*60)
    print("TODAS LAS PRUEBAS COMPLETADAS EXITOSAMENTE")
    print("="*60)
    print("\nPara usar el sistema interactivo, ejecute: py main.py")
    print()


if __name__ == '__main__':
    main()
