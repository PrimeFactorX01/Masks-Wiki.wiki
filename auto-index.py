#! /usr/bin/env python3

""" Generate and print index file for NPCs"""

import os
import textwrap

class Character:
    """ Character and Blurb """
    baseUrl = "https://github.com/PrimeFactorX01/Masks-Wiki/wiki/"

    def __init__(self, name, blurb, filename):
        self.name = name
        self.blurb = blurb
        self.filename = filename[:-9]

        print(self.filename)


    def toAsciidoc(self):
        string = '\n=== ' + self.name + "\n\n"

        string += "".join(self.blurb)

        string += " link:" + Character.baseUrl + self.filename + "[Read more]\n"

        return string

def main():

    names = parseFiles(getFileNames())
    printNpcs(names)

def getFileNames():
    return os.listdir('npc')

def printNpcs(npcList):

    preamble = textwrap.dedent("""\
    = NPC List
    :showtitle!:
    :toc:

    NOTE: This page is automatically generated from the individual character pages.
    Please do not make changes here, as they will be overwritten.
    Instead, follow the link and make changes there and rerun the generator.

    == NPCs

   """)

    with open('Non-Player-Characters.asciidoc', 'w') as file:

        file.write(preamble)


        for npc in npcList:
            file.write(npc.toAsciidoc())

def parseFiles(filenames):

    characters = []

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

            blurb = list()
            if (line == "AKA::"):
                otherName = file.readline().strip()
                otherBlurb = {"see " + name + '\n',}
                alias = Character(otherName, otherBlurb, filename)
                characters.append(alias)
            else:
                blurb.append(line)


            for line in file:
                if line[0:2] == "==":
                    break
                else:
                    blurb.append(line)

            newCharacter = Character(name, blurb[:-1], filename)
            characters.append(newCharacter)


    list.sort(characters, key= lambda x:x.name)
    return characters




if __name__ == '__main__':
    main()
