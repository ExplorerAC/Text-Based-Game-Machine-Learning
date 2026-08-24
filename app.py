from flask import Flask, jsonify, render_template, request, send_from_directory
import os
import sys
import torch

# Add rl module to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'rl'))
import framework
import utils
import agent_dqn

app = Flask(__name__)

# Initialize the game and model once
state_texts = utils.load_data('rl/game.tsv')
dictionary = utils.bag_of_words(state_texts)
state_dim = len(dictionary)

framework.load_game_data()

print("Training DQN agent... This will take a few seconds.")
# Temporarily override parameters for a quick single training run
agent_dqn.NUM_RUNS = 1
agent_dqn.NUM_EPOCHS = 300
agent_dqn.state_dim = state_dim
agent_dqn.dictionary = dictionary # Make dictionary available
agent_dqn.run()
print("Training complete! Agent is now ready.")

current_room_desc = ""
current_quest_desc = ""
terminal = False

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/reset', methods=['POST'])
def reset_game():
    global current_room_desc, current_quest_desc, terminal
    (current_room_desc, current_quest_desc, terminal) = framework.newGame()
    return jsonify({
        "room": current_room_desc,
        "quest": current_quest_desc,
        "terminal": terminal,
        "message": "Game started!"
    })

@app.route('/api/step', methods=['POST'])
def step_game():
    global current_room_desc, current_quest_desc, terminal
    if terminal:
        return jsonify({
            "room": current_room_desc,
            "quest": current_quest_desc,
            "terminal": terminal,
            "message": "Game is already over. Please reset."
        })

    current_state = current_room_desc + current_quest_desc
    current_state_vector = torch.FloatTensor(
        utils.extract_bow_feature_vector(current_state, dictionary))

    # Epsilon greedy with epsilon=0 for pure exploitation (demo mode)
    action_index, object_index = agent_dqn.epsilon_greedy(current_state_vector, epsilon=0.0)
    
    act_str = framework.actions[action_index]
    obj_str = framework.objects[object_index]
    action_taken = f"{act_str} {obj_str}"

    next_room_desc, next_quest_desc, reward, terminal = framework.step_game(
        current_room_desc, current_quest_desc, action_index, object_index)
        
    current_room_desc = next_room_desc
    current_quest_desc = next_quest_desc
    
    return jsonify({
        "room": current_room_desc,
        "quest": current_quest_desc,
        "terminal": terminal,
        "action": action_taken,
        "reward": reward
    })

@app.route('/images/<path:filename>')
def serve_image(filename):
    return send_from_directory('rl', filename)

if __name__ == '__main__':
    # Make sure templates and static directories exist
    os.makedirs('templates', exist_ok=True)
    os.makedirs('static', exist_ok=True)
    app.run(debug=True, port=5000)
