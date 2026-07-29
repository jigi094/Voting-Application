from flask import Flask, jsonify, request
app= Flask(__name__)

# Gloabal Data
votes = {
    "jignesh":0,
    "vanita":0,
    "vijay":0,
    "chirag":0,
}
#Decorator
@app.route("/")
def sample_route():
    return "Welcome to the Voting App"

# Objective is to show data
@app.route("/vote")
def list_in_voiting():
        return votes

# objective is to add vote
@app.route("/vote/<name>")
def update_votes(name):
    if name in votes:
        votes[name] += 1 # add 1 vote every time if you write same name.
        return f"Vote recorded . Thank you {name} !"
    else:
        return f"Congrats {name} you have voted 1st time" , 404 # Show this massages for 1st time voter

# Objective is to show data
@app.route("/results")
def results():
    return jsonify(votes)

#Objective is to show data which is clear.
@app.route("/reset")
def reset():
     votes.clear() # Clear the data.
     return jsonify({"message" : "The voters list is cleared ."})