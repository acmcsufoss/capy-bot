from workers import Response, WorkerEntrypoint
import json

class Default(WorkerEntrypoint):
    async def fetch(self, request):
        if request.method != "POST":
            return Response("Method not allowed", status=405)

        body = await request.text()
        data = json.loads(body)

        if data.get("type") == 1:
            return Response(json.dumps({"type": 1}), content_type="application/json")

        if data.get("type") == 2:
            return Response(json.dumps({
                "type": 4,
                "data": {
                    "content": "hello!!"
                }
            }), content_type="application/json")

        return Response("Unkown interaction", status=400)
