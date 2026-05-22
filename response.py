from flask import jsonify

def api_response(success,message,data=None):
    return jsonify({
        "success": success,
        "message": message,
        "data": data
        })