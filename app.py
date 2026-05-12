from flask import Flask, request, jsonify

app = Flask(__name__)

# In-memory database (list of dictionaries)
students = [
    {"id": 1, "name": "Ali Ahmed", "course": "SE202", "grade": 85},
    {"id": 2, "name": "Sara Khan", "course": "SE202", "grade": 92}
]

# Get all students
@app.route('/api/students', methods=['GET'])
def get_students():
    return jsonify(students)

# Get single student
@app.route('/api/students/<int:student_id>', methods=['GET'])
def get_student(student_id):
    student = next((s for s in students if s['id'] == student_id), None)
    if student:
        return jsonify(student)
    else:
        return jsonify({"error": "Student not found"}), 404

# Create new student
@app.route('/api/students', methods=['POST'])
def create_student():
    data = request.get_json()
    if not data:
        return jsonify({"error": "No data provided"}), 400
        
    new_student = {
        "id": len(students) + 1,
        "name": data.get('name'),
        "course": data.get('course'),
        "grade": data.get('grade')
    }
    students.append(new_student)
    return jsonify(new_student), 201

# Update student
@app.route('/api/students/<int:student_id>', methods=['PUT'])
def update_student(student_id):
    student = next((s for s in students if s['id'] == student_id), None)
    if not student:
        return jsonify({"error": "Student not found"}), 404
    
    data = request.get_json()
    if not data:
        return jsonify({"error": "No data provided"}), 400

    student['name'] = data.get('name', student['name'])
    student['course'] = data.get('course', student['course'])
    student['grade'] = data.get('grade', student['grade'])
    return jsonify(student)

# Delete student
@app.route('/api/students/<int:student_id>', methods=['DELETE'])
def delete_student(student_id):
    global students
    original_length = len(students)
    students = [s for s in students if s['id'] != student_id]
    
    if len(students) == original_length:
        return jsonify({"error": "Student not found"}), 404
        
    return jsonify({"message": "Student deleted"}), 200

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)