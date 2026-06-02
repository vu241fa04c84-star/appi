from flask import Flask, jsonify, request
from pymongo import MongoClient
from bson.objectid import ObjectId

app = Flask(__name__)
 #users = []
client=MongoClient('mongodb+srv://vu241fa04c84_db_user:8978787959@cluster0.rqphorj.mongodb.net/?appName=Cluster0')
db=client["users-crt"]
user_collection=db["users"]
print("DB connected")
@app.route('/')
def home():
    return "hello welcome to flask.Db connected"

@app.route('/users', methods=["GET"])
def get_users():
    users=[]
    users_list=user_collection.find()
    for user in users_list:
        user["_id"]=str(user["_id"])
        users.append(user)
    return jsonify(users)

@app.route('/users', methods=["POST"])
def add_users():
    data = request.get_json()
    
    user = {
        "name": data.get("name"),
        "email": data.get("email")
    }
    
    user_collection.insert_one(user)
    return "user inserted successfully"


@app.route('/users/<id>', methods=["GET"])
def get_user_byid(id):
    user=user_collection.find_one(ObjectId(id))
    if user:
        user["_id"]=str(user["_id"])
        return jsonify(user)
        
      
    return jsonify({"message": "User not found"})

@app.route('/users/<id>',methods=['DELETE'])
def delete_user(id):
    user_collection.delete_one({"_id":objectId(id)})
    return jsonify({"message":"User deleted successfully"})
    #return jsonify({'message':"user not found"}) 


@app.route('/users/<id>', methods=["PUT"])
def update_user(id):
    data=request.get_json();
    updated_data={
        "name":data.get("name"),
        "email":data.get("email")
    }
    user_collection.update_one({"_id":ObjectId(id)},{"$set":updated_data})
    return jsonify({"message":"user updated sucessfully"})
               



if __name__ == "__main__":
    app.run(debug=True)