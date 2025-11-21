# -*- coding: utf-8 -*-

from items import Libro, Revista, Tesis


class FabricaItems(object):
    
    def crear_item(self, tipo_item, datos):
        tipos_disponibles = {
            u'libro': self._crear_libro,
            u'revista': self._crear_revista,
            u'tesis': self._crear_tesis
        }
        
        tipo_normalizado = tipo_item.lower()
        
        if tipo_normalizado not in tipos_disponibles:
            raise ValueError(u"Tipo de ítem no válido: {}".format(tipo_item))
        
        return tipos_disponibles[tipo_normalizado](datos)
    
    def _crear_libro(self, datos):
        return Libro(
            titulo=datos['titulo'],
            autor=datos['autor'],
            anio_publicacion=datos['anio_publicacion'],
            isbn=datos['isbn'],
            numero_paginas=datos['numero_paginas']
        )
    
    def _crear_revista(self, datos):
        return Revista(
            titulo=datos['titulo'],
            autor=datos['autor'],
            anio_publicacion=datos['anio_publicacion'],
            numero_edicion=datos['numero_edicion'],
            mes_publicacion=datos['mes_publicacion']
        )
    
    def _crear_tesis(self, datos):
        return Tesis(
            titulo=datos['titulo'],
            autor=datos['autor'],
            anio_publicacion=datos['anio_publicacion'],
            universidad=datos['universidad'],
            grado_academico=datos['grado_academico']
        )
    
    def obtener_tipos_disponibles(self):
        return [u'libro', u'revista', u'tesis']
