from flask import Flask, jsonify, request

app = Flask(__name__)

# Simple in-memory "database"
students = [
    {"id": 1, "name": "Ali", "grade": "A"},
    {"id": 2, "name": "Sara", "grade": "B"},
]

# GET all students
@app.route("/students", methods=["GET"])
def get_students():
    return jsonify(students), 200

# GET one student by ID
@app.route("/students/<int:student_id>", methods=["GET"])
def get_student(student_id):
    student = next((s for s in students if s["id"] == student_id), None)
    if student:
        return jsonify(student), 200
    return jsonify({"error": "Student not found"}),404

# POST - add a new student
@app.route("/students", methods=["POST"])
def add_student():
    data = request.get_json()
    new_student = {
        "id": len(students) + 1,
        "name": data["name"],
        "grade": data["grade"]
    }
    students.append(new_student)
    return jsonify(new_student), 201

# PUT - update a student
@app.route("/students/<int:student_id>", methods=["PUT"])
def update_student(student_id):
    data = request.get_json()
    student = next((s for s in students if s["id"] == student_id), None)
    if student:
        student["name"] = data.get("name", student["name"])
        student["grade"] = data.get("grade", student["grade"])
        return jsonify(student), 200
    return jsonify({"error": "Student not found"}), 404

# DELETE - remove a student
@app.route("/students/<int:student_id>", methods=["DELETE"])
def delete_student(student_id):
    global students
    students = [s for s in students if s["id"] != student_id]
    return jsonify({"message": "Student deleted"}), 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)