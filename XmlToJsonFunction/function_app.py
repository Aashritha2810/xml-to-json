import azure.functions as func
import json
import xmltodict

app = func.FunctionApp()

@app.route(route="xmltojson", methods=["POST"], auth_level=func.AuthLevel.ANONYMOUS)
def xml_to_json(req: func.HttpRequest) -> func.HttpResponse:

    try:
        # Read XML from request body
        xml = req.get_body().decode("utf-8")

        # Convert XML into Python dictionary
        data = xmltodict.parse(xml)

        # Convert dictionary into JSON
        json_output = json.dumps(data, indent=4)

        return func.HttpResponse(
            json_output,
            mimetype="application/json",
            status_code=200
        )

    except Exception as e:
        return func.HttpResponse(
            str(e),
            status_code=400
        )