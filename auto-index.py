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
        self.filename = filename



    def to_asciicode(self):
        string = '\n== ' + self.name + "\n\n"

        string += "".join(self.blurb)

        string +=  "(link:" + Character.baseUrl + self.filename + "[Read more])\n"

        return string

def main():

    names = parse_files(get_filenames())
    print_npcs(names)

def get_filenames():
    return os.listdir('npc')

def print_npcs(npcList):

    preamble = textwrap.dedent("""\
    = NPC List
    :showtitle!:
    :toc:

    NOTE: This page is automatically generated from the individual character pages.
    Please do not make changes here, as they will be overwritten.
    Instead, follow the link, make changes there and rerun the generator.

    """)

    with open('Non-Player-Characters.asciidoc', 'w') as file:

        file.write(preamble)


        for npc in npcList:
            file.write(npc.to_asciicode())

def see_entry(name:str, other_name: str, link: str) -> Character:

    anchor = Character.baseUrl + "Non-Player-Characters#" + link.replace(' ', '-').lower()
    blurb = {"see: " + anchor + '[' + name + ']\n',}
    print(blurb)
    alias = Character(other_name, blurb, link)

    return alias



def parse_files(filenames):

    characters = []

    for filename in filenames:
        path = "npc/" + filename
        with open(path, 'r') as file:
            filename = filename[:-9]

            name = file.readline()[1:]
            name = name.strip()
            if name == "":
                continue

            file.readline()
            file.readline()

            line = file.readline().strip()

            blurb = list()
            if (line == "AKA::"):
                alias = see_entry(name, file.readline().strip(), filename)
                characters.append(alias)

                # discard next blank line
                file.readline()

            else:
                blurb.append(line + "\n")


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
