# -*- coding: utf-8 -*-

from abc import ABCMeta, abstractmethod


class EstrategiaMulta(object):
    __metaclass__ = ABCMeta
    
    @abstractmethod
    def calcular_multa(self, dias_retraso):
        pass
    
    @abstractmethod
    def obtener_descripcion(self):
        pass


class EstrategiaMultaLibro(EstrategiaMulta):
    
    def __init__(self):
        self.tarifa_por_dia = 2.0
    
    def calcular_multa(self, dias_retraso):
        if dias_retraso <= 0:
            return 0.0
        return dias_retraso * self.tarifa_por_dia
    
    def obtener_descripcion(self):
        return u"Multa para Libros: ${} por día de retraso".format(self.tarifa_por_dia)


class EstrategiaMultaRevista(EstrategiaMulta):
    
    def __init__(self):
        self.tarifa_por_dia = 1.0
        self.tarifa_adicional_semana = 3.0
    
    def calcular_multa(self, dias_retraso):
        if dias_retraso <= 0:
            return 0.0
        
        multa_base = dias_retraso * self.tarifa_por_dia
        
        if dias_retraso > 7:
            semanas_completas = dias_retraso // 7
            multa_adicional = semanas_completas * self.tarifa_adicional_semana
            return multa_base + multa_adicional
        
        return multa_base
    
    def obtener_descripcion(self):
        return u"Multa para Revistas: ${} por día + ${} por semana completa".format(
            self.tarifa_por_dia,
            self.tarifa_adicional_semana
        )


class EstrategiaMultaTesis(EstrategiaMulta):
    
    def __init__(self):
        self.tarifa_por_dia = 5.0
        self.multa_minima = 10.0
    
    def calcular_multa(self, dias_retraso):
        if dias_retraso <= 0:
            return 0.0
        
        multa_calculada = dias_retraso * self.tarifa_por_dia
        
        if multa_calculada < self.multa_minima:
            return self.multa_minima
        
        return multa_calculada
    
    def obtener_descripcion(self):
        return u"Multa para Tesis: ${} por día (mínimo ${})".format(
            self.tarifa_por_dia,
            self.multa_minima
        )


class CalculadorMultas(object):
    
    def __init__(self):
        self.estrategias = {
            u'libro': EstrategiaMultaLibro(),
            u'revista': EstrategiaMultaRevista(),
            u'tesis': EstrategiaMultaTesis()
        }
    
    def calcular_multa_para_item(self, tipo_item, dias_retraso):
        tipo_normalizado = tipo_item.lower()
        
        if tipo_normalizado not in self.estrategias:
            raise ValueError(u"Tipo de ítem no reconocido: {}".format(tipo_item))
        
        estrategia = self.estrategias[tipo_normalizado]
        return estrategia.calcular_multa(dias_retraso)
    
    def obtener_todas_las_tarifas(self):
        descripciones = []
        for estrategia in self.estrategias.values():
            descripciones.append(estrategia.obtener_descripcion())
        return u"\n".join(descripciones)
    
    def cambiar_estrategia(self, tipo_item, nueva_estrategia):
        tipo_normalizado = tipo_item.lower()
        self.estrategias[tipo_normalizado] = nueva_estrategia
