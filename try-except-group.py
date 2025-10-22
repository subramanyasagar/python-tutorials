try:
    try:
        try:
            input()
        except KeyboardInterrupt:
            print("KeyboardInterrupt caught")
            raise ExceptionGroup("Multiple Exceptions happened", [SystemError(1), ValueError(2)])
    except* ValueError as e:
        print("caught Value error in the exception group")
except* SystemError as e:
    print("caught System error in the exception group")        