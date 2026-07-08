import xmltodict
import json

with open("test.xml", "r", encoding="utf-8") as xml_file:
    xml_content = xml_file.read()

data_dict = xmltodict.parse(xml_content)

with open("output.json", "w", encoding="utf-8") as json_file:
    json.dump(data_dict, json_file, indent=4)

print("CONVERSION SUCCESSFUL")