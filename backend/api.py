from flask import Flask, request, jsonify, render_template
from graph_model import RailwayGraph
from scheduler import Scheduler

app = Flask(__name__, template_folder='templates', static_folder='static')

rail_graph = RailwayGraph('data/network.json')
scheduler = Scheduler(rail_graph)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/route', methods=['GET'])
def route_endpoint():
    start     = request.args.get('start')
    goal      = request.args.get('goal')
    algorithm = request.args.get('algorithm', 'astar')

    if not start or not goal:
        app.logger.debug(f"Missing parameter: start={start}, goal={goal}")
        return jsonify({'error': 'start & goal required'}), 400

    app.logger.debug(f"Received routing request: start={start}, goal={goal}, algorithm={algorithm}")
    try:
        data = scheduler.compute_route(start, goal, algorithm)
    except ValueError as ve:
        return jsonify({'error': str(ve)}), 400
    except Exception as ex:
        app.logger.error(f"Error in compute_route: {ex}")
        return jsonify({'error': 'internal server error'}), 500

    if data.get('route') is None:
        app.logger.debug(f"No route found: start={start}, goal={goal}")
        return jsonify({'error': 'no route found'}), 404

    data['algorithm'] = algorithm
    return jsonify(data), 200

if __name__ == '__main__':
    app.run(debug=True, host='127.0.0.1', port=5000)
