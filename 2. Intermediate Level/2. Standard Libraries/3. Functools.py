from functools import cache, partial

# cache makes your function remember answers
# use it when the inputs are always the same
# returns the same output for the same input
@cache
def power(base: int, exponent: int) -> int:
    print(f'Computing {base}^{exponent}')
    return base**exponent


def main() -> None:
    # cached power function
    print('Calculating powers with caching:')
    print('Power of 2^10:', power(2, 10))
    print('Power of 3^5', power(3, 5))
    # this will directly return the cached result
    print('Power of 2^10 again (cached): ', power(2, 10))

    # partial allows you to make a "shortcut" version of a function
    # it locks in some of its input to only let you input the remaining ones
    square = partial(power, exponent=2)
    cube = partial(power, exponent=3)

    print('Square of 5:', square(5))
    print('Cube of 2:', cube(2))
    print('Square of 5 again (cached):', square(5))



if __name__ == '__main__':
    main()