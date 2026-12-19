def sum_of_digits(n):
   return sum(int(i) for i in str(n))


def main():
    n = int(input('enter:'))
    print(sum_of_digits(n))


if __name__ == '__main__':
    main()