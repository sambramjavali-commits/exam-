from exam import payments

def test_payment():
    assert payments("sambram",2,20,"3") == 40

def test_payment1():
    assert payments("manju",4,20,"4")==80

def test_payment2():
    assert payments("aman",3,20,"2") == 60   