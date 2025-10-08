def test(arg1, *arg2EverythinElse, name, **arg3Dict):
    print(arg1)
    print(arg2EverythinElse)
    print(arg3Dict)
    print(name)


#test('1','2','3',23,name='Sagar')


def test1(name, / , **arg2):
    print(name)
    print(arg2)


test1('sagar', name='sagar')    