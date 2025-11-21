# -*- coding: utf-8 -*-

from abc import ABCMeta, abstractmethod


class Item(object):
    __metaclass__ = ABCMeta
    
    def __init__(self, titulo, autor, anio_publicacion):
        self.titulo = titulo
        self.autor = autor
        self.anio_publicacion = anio_publicacion
    
    @abstractmethod
    def obtener_tipo(self):
        pass
    
    @abstractmethod
    def mostrar_informacion(self):
        pass
    
    def obtener_datos_basicos(self):
        return u"Título: {}\nAutor: {}\nAño: {}".format(
            self.titulo,
            self.autor,
            self.anio_publicacion
        )


class Libro(Item):
    
    def __init__(self, titulo, autor, anio_publicacion, isbn, numero_paginas):
        super(Libro, self).__init__(titulo, autor, anio_publicacion)
        self.isbn = isbn
        self.numero_paginas = numero_paginas
    
    def obtener_tipo(self):
        return u"Libro"
    
    def mostrar_informacion(self):
        info = u"\n=== LIBRO ===\n"
        info += self.obtener_datos_basicos()
        info += u"\nISBN: {}".format(self.isbn)
        info += u"\nPáginas: {}".format(self.numero_paginas)
        return info


class Revista(Item):
    
    def __init__(self, titulo, autor, anio_publicacion, numero_edicion, mes_publicacion):
        super(Revista, self).__init__(titulo, autor, anio_publicacion)
        self.numero_edicion = numero_edicion
        self.mes_publicacion = mes_publicacion
    
    def obtener_tipo(self):
        return u"Revista"
    
    def mostrar_informacion(self):
        info = u"\n=== REVISTA ===\n"
        info += self.obtener_datos_basicos()
        info += u"\nEdición: {}".format(self.numero_edicion)
        info += u"\nMes: {}".format(self.mes_publicacion)
        return info


class Tesis(Item):
    
    def __init__(self, titulo, autor, anio_publicacion, universidad, grado_academico):
        super(Tesis, self).__init__(titulo, autor, anio_publicacion)
        self.universidad = universidad
        self.grado_academico = grado_academico
    
    def obtener_tipo(self):
        return u"Tesis"
    
    def mostrar_informacion(self):
        info = u"\n=== TESIS ===\n"
        info += self.obtener_datos_basicos()
        info += u"\nUniversidad: {}".format(self.universidad)
        info += u"\nGrado: {}".format(self.grado_academico)
        return info
