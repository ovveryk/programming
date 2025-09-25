# 3.	 join_words(*args, **kwargs)
# Функція з’єднує рядки. Опції: sep=' ', upper=False.
# Приклад:
# join_words('hello', 'world', sep='-', upper=True) -> 'HELLO-WORLD'
# join_words('a', 'b', 'c') -> 'a b c'


def join_words(*args, **kwargs):

    sep = " "

    if(not kwargs):
       return sep.join(args)  
    
    sep = kwargs['sep']
    upper = kwargs['upper']

    if (upper):
        return sep.join(args).upper()
      

print(join_words('a', 'b', 'c'))
print(join_words('hello', 'world', sep='-', upper=True))

