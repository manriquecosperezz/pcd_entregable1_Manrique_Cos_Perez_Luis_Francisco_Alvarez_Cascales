# IMPLEMENTACIÓN DEL SOFTWARE IMPERIO GALÁCTICO

# importamos ABC (no ABCMeta directamente como clase base) y abstractmethod
from abc import ABC, abstractmethod
from enum import Enum

class ValorInvalidoError(Exception):
    '''Se lanza cuando un argumento tiene un valor fuera de rango o vacío.'''
    pass
class StockError(Exception):
    '''Se lanza cuando el stock no es suficiente'''
    pass
class RepuestoNoEncontradoError(Exception):
    '''Se lanza cuando un repuesto no existe en el almacén'''
    pass

# definimos los tipos enumeraciones para los conjuntos de ubicaciones de la clase Estacion Espacial y el conjunto de clases de Nave Estelar
class EUbicacion(Enum):
    ENDOR = "Endor"
    CUMULO_RAIMOS = "Cúmulo Raimos"
    NEBULOSA_KALIIDA = "Nebulosa Kaliida"

class EClaseNaveEstelar(Enum):
    EJECUTOR = "Ejecutor"
    ECLIPSE = "Eclipse"
    SOBERANO = "Soberano"  

# empezamos con la clase Unidades_Combate_Imperiales ya que no depende de ninguna otra
class Unidades_Combate_Imperiales(ABC):
    """Clase base para cualquier unidad de combate imperial"""
    
    def __init__(self, id_combate: str, clave: int):
        if not id_combate.strip():
            raise ValorInvalidoError("El identificador de combate no puede estar vacío")
        if clave < 0:   
            raise ValorInvalidoError("La clave cifrada no puede ser negativa")
        
        self._id_combat = id_combate
        self._clave = clave

# seguimos con la clase Nave que hereda de la clase anterior
class Nave(Unidades_Combate_Imperiales):
    """Clase abstracta para las naves, que también hereda de UnidadCombate"""
    
    def __init__(self, id_combat: str, clave: int, nombre: str, catalogo_piezas_repuesto: list):
        super().__init__(id_combat, clave)
        
        if not nombre.strip():
            raise ValorInvalidoError("El nombre de la nave no puede estar vacío")
        if catalogo_piezas_repuesto is None:
            raise ValorInvalidoError("El catálogo de piezas no puede ser None")
        
        self._nombre = nombre
        self._catalogo_piezas_repuesto = catalogo_piezas_repuesto

    def obtener_nombre(self):
        return self._nombre
    def obtener_catalogo(self):
        return self._catalogo_piezas_repuesto
    def agregar_pieza(self, pieza_nueva: str):
        if not pieza.strip():
            raise ValorInvalidoError("El nombre de la pieza no puede estar vacío")
        for pieza in self._catalogo_piezas_repuesto:
            if pieza == pieza_nueva:
                print(f'Ya existe {pieza_nueva} en el catalogo de piezas de repuesto de la nave') 
        self._catalogo_piezas_repuesto.append(pieza_nueva)   

    @abstractmethod #será un metodo abstracto que heredarán las tres clases hijas
    def obtener_info_nave(self):
        pass
    def __str__(self):
        return self.obtener_info_nave()

# la clase Nave tiene tres clases hijas: Estacion Espacial, Nave Estelar y Caza Estelar
class EstacionEspacial(Nave):
    def __init__(self, id_combat: str, clave: int, nombre: str, catalogo_piezas_repuesto: list, tripulacion: int, pasaje: int, ubicacion: EUbicacion):
        super().__init__(id_combat, clave, nombre, catalogo_piezas_repuesto)
        
        if tripulacion <0 or pasaje <0:
            raise ValorInvalidoError('No puede ser un valor menor que 0')
        
        self._tripulacion = tripulacion
        self._pasaje = pasaje
        self._ubicacion = ubicacion


    def obtener_info_nave(self):
        return (f"Estacion espacial -> Nombre: {self._nombre}, "
                f"Tripulación: {self._tripulacion}, Pasaje: {self._pasaje}, "
                f"Ubicación: {self._ubicacion.value}, "
                f"ID combate: {self._id_combat}, Clave: {self._clave}")


class NaveEstelar(Nave):
    def __init__(self, id_combat: str, clave: int, nombre: str, catalogo_piezas_repuesto: list, tripulacion: int, pasaje: int, clase: EClaseNaveEstelar):
        super().__init__(id_combat, clave, nombre, catalogo_piezas_repuesto)
        
        if tripulacion <0 or pasaje <0:
            raise ValorInvalidoError('No puede ser un valor menor que 0')
        
        self._tripulacion = tripulacion
        self._pasaje = pasaje
        self._clase = clase

    def obtener_info_nave(self):
        return (f"Nombre: {self._nombre}, "
                f"Tripulación: {self._tripulacion}, Pasaje: {self._pasaje}, "
                f"Clase: {self._clase.value}, "
                f"ID combate: {self._id_combat}, Clave: {self._clave}")


class CazaEstelar(Nave):
    def __init__(self, id_combat: str, clave: int, nombre: str, catalogo_piezas_repuesto: list, dotacion: float):
        super().__init__(id_combat, clave, nombre, catalogo_piezas_repuesto)
        
        if dotacion < 0:
            raise ValorInvalidoError('La dotación no puede ser menor que 0')
        
        self._dotacion = dotacion

    def obtener_info_nave(self):
        return (f"Nombre: {self._nombre}, "
                f"Dotación: {self._dotacion}, "
                f"ID combate: {self._id_combat}, Clave: {self._clave}")


# luego tenemos la relación entre los respuestos y el almacén, los repuestos se guardan en el almacén, por tanto debemos tener los repuesto creados, y una vez estos existan ya podremos guardarlos en el almacen.
# el enunciado pide explícitamente que la cantidad sea privada, luego usamos __cantidad
class Repuesto:
    def __init__(self, nombre: str, proveedor: str, cantidad_disp: int, precio: float):
        
        if not nombre.strip() or not proveedor.strip():
            raise ValorInvalidoError('Los nombres del repuesto y su proveedor no pueden ser texto vacío')
        
        if precio <=0 :
            raise ValorInvalidoError('El precio del respuesto debe ser positivo')
        
        if cantidad_disp <0:
            raise ValorInvalidoError('La cantidad del repuesto no debe ser menor que 0')
        
        self._nombre = nombre
        self._proveedor = proveedor
        self.__cantidad_disp = cantidad_disp   
        self._precio = precio
        
    def obtener_nombre(self):
        return self._nombre
    def obtener_proveedor(self):
        return self._proveedor
    def obtener_cantidad(self):
        return self.__cantidad_disp
    def obtener_precio(self):
        return self._precio
    
    # actualizamos la cantidad de un repuesto sumándole la cantidad deseada a la cantidad actual de dicho repuesto
    def actualizar_cantidad(self, cantidad: int):
        nueva_cant = self.__cantidad_disp + cantidad
        if nueva_cant < 0:
            raise StockError(f"Stock insuficiente: no se puede reducir por debajo de 0 "
            f"(cantidad actual={self.__cantidad_disp}, cambio={cantidad}).")
        self.__cantidad_disp = nueva_cant
        return self.__cantidad_disp
    
    def __str__(self):
        return (f'Repuesto: {self._nombre} '
                f'Proveedor: {self._proveedor}'
                f'Cantidad disponible del repuesto: {self.__cantidad_disp}'
                f'Precio: {self._precio}')


class Almacen:
    def __init__(self, nombre: str, localizacion: str, lista_repuestos: list[Repuesto]):
       
        if not nombre.strip():
            raise ValorInvalidoError('El nombre no puede ser texto vacío')
        if not localizacion.strip():
            raise ValorInvalidoError('La localización no puede ser texto vacío')
        
        self._nombre = nombre
        self._localizacion = localizacion
        self._lista_repuestos = lista_repuestos

    def obtener_nombre(self):
        return self._nombre

    def consultar_repuesto(self, nombre_repuesto: str):
        for repuesto in self._lista_repuestos: #estamos buscando en una lista de instancias de la clase Repuesto, por eso luego obtenemos el nombre del repuesto con el método obtener_nombre()
            if repuesto.obtener_nombre() == nombre_repuesto:
                print(f"Sí se dispone del repuesto '{nombre_repuesto}'.")
                return True
        print(f"El repuesto '{nombre_repuesto}' no está en el almacén.")
        return False

    def agrega_repuesto(self, nuevo_repuesto: Repuesto):
        self._lista_repuestos.append(nuevo_repuesto)
        print(f"El repuesto '{nuevo_repuesto.obtener_nombre()}' ha sido añadido al almacén.")

    # una vez añadido dicho repuesto, se debe actualizar el stock de dicho repuesto en el almacén
    def actualizar_stock(self, nombre_repuesto: str, cantidad_a_actualizar: int):
        for pieza in self._lista_repuestos:
            if pieza.obtener_nombre() == nombre_repuesto:
                try:
                    pieza.actualizar_cantidad(cantidad_a_actualizar) # llamamos al actualizar_cantidad de respuesto y si da negativo salta el error
                except ValorInvalidoError as e:
                    print(f"Error al actualizar stock: {e}")
                    return False
                print(f"Stock actualizado. '{nombre_repuesto}' ahora tiene "
                      f"{pieza.obtener_cantidad()} unidades.")
                return True
        raise RepuestoNoEncontradoError(
            f"No se puede actualizar: el repuesto '{nombre_repuesto}' "
            f"no existe en el almacén '{self._nombre}'."
        )

    def __str__(self):
        nombres = []
        for r in self._lista_repuestos:
            nombres.append(r.obtener_nombre())
        return (f"Almacen {self._nombre}, en localizacion {self._localizacion} tiene repuestos: {nombres}")

class FlotaEspacial:
    def __init__(self, naves: list, almacenes: list):
        self._naves = naves
        self._almacenes = almacenes

    def obtener_naves(self):
        return self._naves
    def obtener_almacenes(self):
        return self._almacenes
    def contar_naves(self):
        print(f"En la flota hay un total de {len(self._naves)} naves.")
    def agregar_nave(self, nueva_nave: Nave):
        self._naves.append(nueva_nave)

    def agregar_almacen(self, nuevo_almacen: Almacen):
        self._almacenes.append(nuevo_almacen)

    def buscar_nave(self, id_combat: str):
        for nave in self._naves:
            if nave._id_combat == id_combat:
                return nave
        raise ValorInvalidoError(
            f"No se encontró ninguna nave con id_combat='{id_combat}'."
        )

    def __str__(self):
        return (f"FlotaEspacial(naves={len(self._naves)}, "
                f"almacenes={len(self._almacenes)})")
  
    
# programa principal

if __name__ == "__main__":

    estacion = EstacionEspacial("E1", 111, "Base1", ["p1", "p2"], 10, 2, EUbicacion.ENDOR)
    print(estacion)

    nave = NaveEstelar("N1", 222, "Nave1", ["p3"], 20, 5, EClaseNaveEstelar.EJECUTOR)
    print(nave)

    caza = CazaEstelar("C1", 333, "Caza1", ["p4"], 1)
    print(caza)

    r1 = Repuesto("R1", "Prov1", 5, 100.0)
    r2 = Repuesto("R2", "Prov2", 3, 200.0)
    print(r1)
    print(r2)

    almacen = Almacen("A1", "Zona1", [r1, r2])
    print(almacen)

    almacen.consultar_repuesto("R1")
    almacen.consultar_repuesto("R3")

    almacen.actualizar_stock("R1", 2)

    nuevo_repuesto = Repuesto("R3", "Prov3", 4, 150.0)
    almacen.agrega_repuesto(nuevo_repuesto)

    almacen.consultar_repuesto("R3")

    flota = FlotaEspacial([estacion, nave, caza], [almacen])

    flota.contar_naves()

    print(flota)

    encontrada = flota.buscar_nave("C1")

    print(f"Nave encontrada por ID: {encontrada}")


# hacemos ahora una prueba de excepciones controladas para comprobar que el programa maneja bien los errores

    print("Prueba de excepciones:")

    try:
        CazaEstelar("X", 1, "Test", [], dotacion=-5) # error en nave
    except ValorInvalidoError as e:
        print(f"Excepción capturada {e}")

    try:
        Repuesto("", "Prov", 5, 100.0) # error en repuesto
    except ValorInvalidoError as e:
        print(f"Excepción capturada {e}")

    try:
        almacen.actualizar_stock("NO_EXISTE", 1) # error al actuzalizar un repuesto que no existe
    except RepuestoNoEncontradoError as e:
        print(f"Excepción capturada {e}")

    try:
        almacen.actualizar_stock("R1", -20) # error por stock negativo
    except StockError as e:
        print(f"Excepción capturada {e}")