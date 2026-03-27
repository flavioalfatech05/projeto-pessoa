from codigo.pessoa import *

def test_envelhecer():
    pessoa = Pessoa()
    pessoa.set_idade(20)
    pessoa.envelhecer()
    assert pessoa.get_idade() == 21

def test_crescer_menor():
    pessoa = Pessoa()
    pessoa.set_idade(20)
    pessoa.set_altura(1.70)
    pessoa.crescer(0.05)
    assert pessoa.get_altura() == 1.75

def test_nao_crescer_maior_21():
    pessoa = Pessoa()
    pessoa.set_idade(28)
    pessoa.set_altura(1.70)
    pessoa.crescer(0.05)
    assert pessoa.get_altura() == 1.70

def test_ganhar_peso():
    pessoa = Pessoa()
    pessoa.set_peso(75.6)
    pessoa.ganhar_peso(1.0)
    assert pessoa.get_peso() == 76.6

def test_perder_peso():
    pessoa = Pessoa()
    pessoa.set_peso(75.6)
    pessoa.perder_peso(10.0)
    assert pessoa.get_peso() == 65.6

def test_nao_peso_negativo():
    pessoa = Pessoa()
    pessoa.set_peso(70.0)
    pessoa.perder_peso(80.0)
    assert pessoa.get_peso() == 0