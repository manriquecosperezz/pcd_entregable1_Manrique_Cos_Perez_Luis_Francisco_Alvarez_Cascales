import pytest
from imperio_version_final import (Repuesto, Almacen, FlotaEspacial, CazaEstelar, ValorInvalidoError, StockError, RepuestoNoEncontradoError)

# creamos un repuesto base, un almacén vacío y una flota para poder usarlos

@pytest.fixture
def repuesto_base():
    return Repuesto('R1', 'Prov1', 6, 100.0)

@pytest.fixture
def almacen_vacio():
    return Almacen('A1', 'Zona1', [])

@pytest.fixture
def caza_base():
    return CazaEstelar('C1', 42, 'Caza1', [], dotacion=1)

@pytest.fixture
def flota_base(caza_base):
    return FlotaEspacial(naves=[caza_base], almacenes=[])

# se comprueba que el fixture está bien creado
def test_creacion_repuesto(repuesto_base):
    assert repuesto_base.obtener_nombre() == 'R1'
    assert repuesto_base.obtener_cantidad() == 6

# comprueba que salta la excepción del error cuando el nombre del repuesto está vacío
def test_repuesto_nombre_vacio_lanza_error():
    with pytest.raises(ValorInvalidoError):
        Repuesto('   ', 'ProvX', 10, 50.0)

# probamos el método que actualiza la cantidad del repuesto
def test_repuesto_actualizar_cantidad(repuesto_base):
    repuesto_base.actualizar_cantidad(4)
    assert repuesto_base.obtener_cantidad() == 10

# comprobamos que se lanza la excepción StockError cuando el stock queda negativo
def test_repuesto_actualizar_cantidad_negativa(repuesto_base):
    with pytest.raises(StockError):
        repuesto_base.actualizar_cantidad(-10)

# comprobamos que el almacén pueda guardar el repuesto
def test_almacen_agrega_repuesto(almacen_vacio, repuesto_base):
    almacen_vacio.agrega_repuesto(repuesto_base)
    assert almacen_vacio.consultar_repuesto('R1') == True


# comprobamos que se lanza la excepción cuando el repuesto no existe
def test_almacen_actualizar_stock_inexistente(almacen_vacio):
    with pytest.raises(RepuestoNoEncontradoError):
        almacen_vacio.actualizar_stock('NO_EXISTE', 1)

# comprobamos que no se pueden crear cazas con dotación negativa
def test_crear_caza_estelar_dotacion_negativa():
    with pytest.raises(ValorInvalidoError):
        CazaEstelar('C1', 42, 'Caza1', [], dotacion=-5)