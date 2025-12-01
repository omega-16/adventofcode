#!/usr/bin/env python3

from argparse import ArgumentParser


def solve_puzzle_01(input):
    # print(input, '\n')

    zeroes = 0
    dial = 50
    print('Initial dial position:', dial)

    for instruction in input:
        # print(instruction)

        if instruction == '':
            continue

        # TODO: would be safer using a regex match or so
        rotation = int(instruction[1:len(instruction)])
        match instruction[0]:
            case 'L':
                dial -= rotation
            case 'R':
                dial += rotation
            case _:
                print('oops')

        dial %= 100

        if dial == 0:
            zeroes += 1

        # print(instruction, dial)

    print('\nThe password is :', zeroes)


def get_input_from_file():
    file_path = 'inputs/day-01-part-01-example.txt'
    file_path = 'inputs/day-01-part-01.txt'

    file = open(file_path, 'r')
    content = file.read()
    file.close()

    return content.split('\n')


def main():
    # print(get_input_from_file())
    solve_puzzle_01(get_input_from_file())


if __name__ == '__main__':
    main()
