import xml.etree.ElementTree as ET
import json

def xml_to_dict(element):
    result = {}

    if list(element):
        for child in element:
            result[child.tag] = xml_to_dict(child)
    else:
        return element.text

    return result

tree = ET.parse("test.xml")
root = tree.getroot()

data = {root.tag: xml_to_dict(root)}

with open("output.json", "w", encoding="utf-8") as f:
    json.dump(data, f, indent=4)

print("Done")