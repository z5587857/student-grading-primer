from flask import Flask, jsonify, request
from flask_cors import CORS

import db

app = Flask(__name__)
CORS(app)

# Instructions:
# - Use the functions in backend/db.py in your implementation.
# - You are free to use additional data structures in your solution
# - You must define and tell your tutor one edge case you have devised and how you have addressed this

@app.route("/students")
def get_students():
    """
    Route to fetch all students from the database
    return: Array of student objects
    """
<<<<<<< HEAD
    student_dicts = db.get_all_students()
    return jsonify(
        student_dicts
    ), 200
=======
    # TODO: replace with your implementation. This is a mock response
    return jsonify([
        {'course': 'COMP1531', 'id': 1, 'mark': 85, 'name': 'Alice Zhang'},
        {'course': 'COMP1531', 'id': 2, 'mark': 72, 'name': 'Bob Smith'}
    ]), 200
>>>>>>> origin/eric/stats-feature


@app.route("/students", methods=["POST"])
def create_student():
    """
    Route to create a new student
    param name: The name of the student (from request body)
    param course: The course the student is enrolled in (from request body)
    param mark: The mark the student received (from request body)
    return: The created student if successful
    """
<<<<<<< HEAD
    student_data = request.json
    name = student_data["name"]
    course = student_data["course"]
    mark = student_data["mark"]
    if not (name and course):
        return 404
    if not mark:
        mark = 0
    student = db.insert_student(name, course, mark)
    return jsonify(student), 200
=======

    # Getting the request body - replace with your implementation
    student_data = request.json

    pass

>>>>>>> origin/eric/stats-feature

@app.route("/students/<int:student_id>", methods=["PUT"])
def update_student(student_id):
    """
    Route to update student details by id
    param name: The name of the student (from request body)
    param course: The course the student is enrolled in (from request body)
    param mark: The mark the student received (from request body)
    return: The updated student if successful
    """
<<<<<<< HEAD
    student = db.get_student_by_id(student_id)
    student_data = request.json
    if not student:
        return 404
    student = db.update_student(student_id, student_data["name"], student_data["course"], student_data["mark"])
    return jsonify(student), 200
=======
    pass  # replace with your implementation
>>>>>>> origin/eric/stats-feature


@app.route("/students/<int:student_id>", methods=["DELETE"])
def delete_student(student_id):
    """
    Route to delete student by id
    return: The deleted student
    """
<<<<<<< HEAD
    student = db.get_student_by_id(student_id)
    if not student:
        return 404
    db.delete_student(student_id)
    return jsonify(student), 200
=======
    pass  # replace with your implementation
>>>>>>> origin/eric/stats-feature


@app.route("/stats")
def get_stats():
    """
    Route to show the stats of all student marks 
    return: An object with the stats (count, average, min, max)
    """
<<<<<<< HEAD
    student_dicts = db.get_all_students()
    min = 100
    max = 0
    count = 0
    total_marks = 0
    for student in student_dicts:
        count += 1
        mark = student["mark"]
        total_marks += mark
        if mark < min:
            min = mark
        if mark > max:
            max = mark
    if (count > 0):
        average = total_marks / count
    else:
        average = 0
    return {"count": count, "average": average, "min": min, "max": max}, 200
=======
    pass  # replace with your implementation
>>>>>>> origin/eric/stats-feature


@app.route("/")
def health():
    """Health check."""
    return {"status": "ok"}


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
