#! /usr/bin/env python3

""" Generate and print index file for NPCs"""

import os
import re


def main():

    names = parseFiles(getFileNames())
    printNpcs(names)

def getFileNames():
    return os.listdir('npc')

def printNpcs(npcList):

    with open('npc-list.asciidoc', 'w') as file:

        file.write('= NPC List\n:showtitle!:\n\n')
        file.writelines(npcList)

def parseFiles(filenames):

    names = []
    blurbs = {}

    for filename in filenames:
        path = "npc/" + filename
        with open(path, 'r') as file:

            name = file.readline()[1:]
            name = name.strip()
            if name == "":
                continue
            names.append(name)
            print(name)


            print(file.readline())
            print(file.readline())

            line = file.readline().strip()
            print(line)

            if (line == "AKA::"):
                otherName = file.readline().strip()
                names.append(otherName)
                blurbs[otherName] = "see " + name + '\n'

            blurb = ""

            for line in file:
                if line[0:2] == "==":
                    break
                else:
                    blurb += line

            blurbs[name] = blurb

    print(names)
    return names




if __name__ == '__main__':
    main()
