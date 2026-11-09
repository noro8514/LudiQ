import os
from dotenv import load_dotenv
from flask import Flask, request, abort, render_template
from flask_cors import CORS
from simulator import simulate_circuit
import json

import sentry_sdk

load_dotenv()

app = Flask(__name__)
CORS(app)

@app.route('/')
def index():
    return "Test Route"

@app.route('/analyze_circuit', methods=['POST'])
def analyze_circuit():
    if not request.is_json:
        abort(400, description="Request must be JSON")
    
    data = request.get_json()

    version = data.get('schema_version')
    id = data.get('export_id')
    utc = data.get('exported_at_utc')
    qubits = data.get('num_qubits')
    clbits = data.get('num_clbits')
    order = data.get('qubit_order')
    operation_list = data.get('operations')

    counts = simulate_circuit(qubits, operation_list)

    return {"simulated_counts": counts}, 200

if __name__ == '__main__':
    app.run()