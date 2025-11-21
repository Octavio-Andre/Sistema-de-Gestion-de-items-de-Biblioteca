# -*- coding: utf-8 -*-

import sys
reload(sys)
sys.setdefaultencoding('utf-8')

from fabrica import FabricaItems
from decoradores import DecoradorReservable, DecoradorDigital
from estrategias import CalculadorMultas


class SistemaBiblioteca(object):
    
    def __init__(self):
        self.fabrica = FabricaItems()
        self.calculador_multas = CalculadorMultas()
        self.items_registrados = []
    
    def mostrar_menu_principal(self):
        print("\n" + "="*50)
        print("  SISTEMA DE GESTION DE ITEMS DE BIBLIOTECA")
        print("="*50)
        print("1. Crear nuevo item")
        print("2. Listar todos los items")
        print("3. Decorar item (agregar funcionalidad)")
        print("4. Calcular multa por retraso")
        print("5. Ver tarifas de multas")
        print("6. Salir")
        print("="*50)
    
    def crear_item(self):
        print("\n--- CREAR NUEVO ITEM ---")
        print("Tipos disponibles: {}".format(", ".join(self.fabrica.obtener_tipos_disponibles())))
        
        tipo_item = raw_input("Tipo de item: ")
        titulo = raw_input("Titulo: ")
        autor = raw_input("Autor: ")
        anio = raw_input("Anio de publicacion: ")
        
        datos = {
            'titulo': titulo,
            'autor': autor,
            'anio_publicacion': anio
        }
        
        if tipo_item.lower() == 'libro':
            isbn = raw_input("ISBN: ")
            paginas = raw_input("Numero de paginas: ")
            datos['isbn'] = isbn
            datos['numero_paginas'] = paginas
        
        elif tipo_item.lower() == 'revista':
            edicion = raw_input("Numero de edicion: ")
            mes = raw_input("Mes de publicacion: ")
            datos['numero_edicion'] = edicion
            datos['mes_publicacion'] = mes
        
        elif tipo_item.lower() == 'tesis':
            universidad = raw_input("Universidad: ")
            grado = raw_input("Grado academico: ")
            datos['universidad'] = universidad
            datos['grado_academico'] = grado
        
        else:
            print("Tipo de item no valido")
            return
        
        try:
            item = self.fabrica.crear_item(tipo_item, datos)
            self.items_registrados.append(item)
            print("\n[OK] Item creado exitosamente")
        except Exception as e:
            print("\n[ERROR] Error al crear item: {}".format(e))
    
    def listar_items(self):
        print("\n--- LISTA DE ITEMS REGISTRADOS ---")
        
        if not self.items_registrados:
            print("No hay items registrados")
            return
        
        for indice, item in enumerate(self.items_registrados):
            print("\n[{}] {}".format(indice, item.mostrar_informacion()))
    
    def decorar_item(self):
        if not self.items_registrados:
            print("\nNo hay items para decorar")
            return
        
        print("\n--- DECORAR ITEM ---")
        self.listar_items()
        
        try:
            indice = int(raw_input("\nSeleccione el numero de item: "))
            
            if indice < 0 or indice >= len(self.items_registrados):
                print("Indice no valido")
                return
            
            print("\nTipos de decoracion:")
            print("1. Reservable")
            print("2. Digital")
            
            tipo_decorador = raw_input("Seleccione tipo: ")
            
            if tipo_decorador == '1':
                usuario = raw_input("Nombre de usuario: ")
                fecha = raw_input("Fecha de reserva: ")
                
                item_decorado = DecoradorReservable(
                    self.items_registrados[indice],
                    usuario,
                    fecha
                )
                self.items_registrados[indice] = item_decorado
                print("\n[OK] Item decorado como Reservable")
            
            elif tipo_decorador == '2':
                url = raw_input("URL del archivo: ")
                formato = raw_input("Formato (PDF, EPUB, etc.): ")
                tamanio = raw_input("Tamanio en MB: ")
                
                item_decorado = DecoradorDigital(
                    self.items_registrados[indice],
                    url,
                    formato,
                    tamanio
                )
                self.items_registrados[indice] = item_decorado
                print("\n[OK] Item decorado como Digital")
            
            else:
                print("Opcion no valida")
        
        except ValueError:
            print("Debe ingresar un numero valido")
        except Exception as e:
            print("Error: {}".format(e))
    
    def calcular_multa(self):
        print("\n--- CALCULAR MULTA POR RETRASO ---")
        
        tipo_item = raw_input("Tipo de item (libro/revista/tesis): ")
        
        try:
            dias_retraso = int(raw_input("Dias de retraso: "))
            multa = self.calculador_multas.calcular_multa_para_item(tipo_item, dias_retraso)
            
            print("\n" + "-"*40)
            print("Tipo: {}".format(tipo_item.capitalize()))
            print("Dias de retraso: {}".format(dias_retraso))
            print("Multa total: ${:.2f}".format(multa))
            print("-"*40)
        
        except ValueError as e:
            print("Error: {}".format(e))
        except Exception as e:
            print("Error inesperado: {}".format(e))
    
    def mostrar_tarifas(self):
        print("\n--- TARIFAS DE MULTAS ---")
        print(self.calculador_multas.obtener_todas_las_tarifas())
        print("-"*40)
    
    def ejecutar(self):
        while True:
            self.mostrar_menu_principal()
            
            opcion = raw_input("\nSeleccione una opcion: ")
            
            if opcion == '1':
                self.crear_item()
            elif opcion == '2':
                self.listar_items()
            elif opcion == '3':
                self.decorar_item()
            elif opcion == '4':
                self.calcular_multa()
            elif opcion == '5':
                self.mostrar_tarifas()
            elif opcion == '6':
                print("\nHasta luego!")
                sys.exit(0)
            else:
                print("\nOpcion no valida. Intente nuevamente.")


def main():
    sistema = SistemaBiblioteca()
    sistema.ejecutar()


if __name__ == '__main__':
    main()
