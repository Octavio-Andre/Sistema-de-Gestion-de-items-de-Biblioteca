# -*- coding: utf-8 -*-

from abc import ABCMeta, abstractmethod


class DecoradorItem(object):
    __metaclass__ = ABCMeta
    
    def __init__(self, item_decorado):
        self.item_decorado = item_decorado
    
    def obtener_tipo(self):
        return self.item_decorado.obtener_tipo()
    
    @abstractmethod
    def mostrar_informacion(self):
        pass


class DecoradorReservable(DecoradorItem):
    
    def __init__(self, item_decorado, nombre_usuario, fecha_reserva):
        super(DecoradorReservable, self).__init__(item_decorado)
        self.nombre_usuario = nombre_usuario
        self.fecha_reserva = fecha_reserva
        self.esta_reservado = True
    
    def mostrar_informacion(self):
        informacion_base = self.item_decorado.mostrar_informacion()
        informacion_reserva = u"\n--- RESERVADO ---"
        informacion_reserva += u"\nUsuario: {}".format(self.nombre_usuario)
        informacion_reserva += u"\nFecha Reserva: {}".format(self.fecha_reserva)
        informacion_reserva += u"\nEstado: {}".format(
            u"Reservado" if self.esta_reservado else u"Disponible"
        )
        return informacion_base + informacion_reserva
    
    def cancelar_reserva(self):
        self.esta_reservado = False
    
    def confirmar_reserva(self):
        self.esta_reservado = True


class DecoradorDigital(DecoradorItem):
    
    def __init__(self, item_decorado, url_archivo, formato_digital, tamanio_mb):
        super(DecoradorDigital, self).__init__(item_decorado)
        self.url_archivo = url_archivo
        self.formato_digital = formato_digital
        self.tamanio_mb = tamanio_mb
    
    def mostrar_informacion(self):
        informacion_base = self.item_decorado.mostrar_informacion()
        informacion_digital = u"\n--- VERSIÓN DIGITAL ---"
        informacion_digital += u"\nURL: {}".format(self.url_archivo)
        informacion_digital += u"\nFormato: {}".format(self.formato_digital)
        informacion_digital += u"\nTamaño: {} MB".format(self.tamanio_mb)
        return informacion_base + informacion_digital
    
    def obtener_enlace_descarga(self):
        return self.url_archivo


class DecoradorMultiple(DecoradorItem):
    
    def __init__(self, item_decorado):
        super(DecoradorMultiple, self).__init__(item_decorado)
        self.decoradores_aplicados = []
    
    def agregar_decorador(self, decorador):
        self.decoradores_aplicados.append(decorador)
    
    def mostrar_informacion(self):
        informacion = self.item_decorado.mostrar_informacion()
        for decorador in self.decoradores_aplicados:
            informacion += u"\n" + decorador
        return informacion
