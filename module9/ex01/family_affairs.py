#!/usr/bin/env py


def find_the_redheads(family):
    return list(filter(lambda first_name: family[first_name] == "red", family.keys()))


dupont_family = {
    "florian": "red",
    "marie": "blond",
    "virginie": "brunette",
    "david": "red",
    "franck": "red",
}
print(find_the_redheads(dupont_family))
