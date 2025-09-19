import os
import yaml
import psycopg2
from flask import Flask, jsonify, abort

app = Flask(__name__)

CONFIG_FILE_PATH = '/ancorr/config/mappings.yaml'

def load_mappings():
    """Carga las definiciones de los endpoints desde el archivo YAML."""
    try:
        with open(CONFIG_FILE_PATH, 'r') as stream:
            return yaml.safe_load(stream).get('mappings', [])
    except FileNotFoundError:
        print(f"ERROR: Config file {CONFIG_FILE_PATH} not found.")
        return []

api_mappings = load_mappings()

db_config = {
    'user': os.getenv('POSTGRES_USER'),
    'password': os.getenv('POSTGRES_PASSWORD'),
    'host': os.getenv('LEGACY_DB_HOST'),
    'database': os.getenv('POSTGRES_DB'),
    'port': int(os.getenv('POSTGRES_PORT'))
}

def transform_data(db_rows, column_names, column_mapping):
    result_list = []
    api_to_db_map = {v: k for k, v in column_mapping.items()}

    for row in db_rows:
        result_dict = {}
        for col_name, value in zip(column_names, row):
            if col_name in api_to_db_map:
                api_field_name = api_to_db_map[col_name]
                result_dict[api_field_name] = value
        result_list.append(result_dict)

    return result_list

@app.route("/api/<string:endpoint_path>")
def get_data(endpoint_path):
    target_mapping = None
    requested_api_endpoint = "/" + endpoint_path

    for mapping in api_mappings:
        if mapping.get('api_endpoint') == requested_api_endpoint:
            target_mapping = mapping
            break

    if not target_mapping:
        abort(404, description=f"Endpoint '{requested_api_endpoint}' no encontrado.")

    query = target_mapping.get('query')
    column_mapping = target_mapping.get('columns', {})

    try:
        conn = psycopg2.connect(**db_config)
        cur = conn.cursor()

        cur.execute(query)
        rows = cur.fetchall()

        column_names = [desc[0] for desc in cur.description]

        cur.close()
        conn.close()

        transformed_rows = transform_data(rows, column_names, column_mapping)
        return jsonify(transformed_rows)

    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=3000)
