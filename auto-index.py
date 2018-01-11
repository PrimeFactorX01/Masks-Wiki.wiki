#! /usr/bin/env python3

""" Generate and print index file for NPCs"""

import os
import re

class Character:
    """ Character and Blurb """

    def __init__(self, name, blurb):
        self.name = name
        self.blurb = blurb


    def toAsciidoc(self):
        string = self.name + "\n\n"

        return string

def main():

    names = parseFiles(getFileNames())
    printNpcs(names)

def getFileNames():
    return os.listdir('npc')

def printNpcs(npcList):

    with open('npc-list.asciidoc', 'w') as file:

        file.write('= NPC List\n:showtitle!:\n\n')
        # file.writelines(npcList)

def parseFiles(filenames):

    characters = []
    names = []
    blurbs = {}

    for filename in filenames:
        path = "npc/" + filename
        with open(path, 'r') as file:

            name = file.readline()[1:]
            name = name.strip()
            if name == "":
                continue

            file.readline()
            file.readline()

            line = file.readline().strip()

            blurb = []
            if (line == "AKA::"):
                otherName = file.readline().strip()
                blurb = {"see " + name + '\n',}
                alias = Character(otherName, blurb)
                characters.append(alias)

            blurb = []

            for line in file:
                if line[0:2] == "==":
                    break
                else:
                    blurb.append(line)

            newCharacter = Character(name, blurb)
            characters.append(newCharacter)

    for char in characters:
        print(char.toAsciidoc())




if __name__ == '__main__':
    main()
