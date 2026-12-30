from django.shortcuts import render

# Create your views here.
from django.shortcuts import render, redirect
from .storage import load_data, save_data


def home(request):
    return render(request, 'records/home.html')


def students(request):

    data = load_data()

    search = request.GET.get('search', '').lower()

    student_list = data['students']

    if search:
        student_list = [
            s for s in student_list
            if search in s['name'].lower()
        ]

    return render(request, 'records/students.html', {
        'students': student_list
    })


def add_student(request):

    if request.method == 'POST':

        data = load_data()

        student_id = max(
            [s['id'] for s in data['students']],
            default=0
        ) + 1

        student = {
            'id': student_id,
            'name': request.POST['name'],
            'age': int(request.POST['age']),
            'courses': []
        }

        data['students'].append(student)

        save_data(data)

        return redirect('students')

    return render(request, 'records/add_student.html')


def delete_student(request, id):

    if request.method == 'POST':

        data = load_data()

        data['students'] = [
            s for s in data['students']
            if s['id'] != id
        ]

        for course in data['courses']:
            course['students'] = [
                sid for sid in course['students']
                if sid != id
            ]

        save_data(data)

    return redirect('students')


def add_course(request):

    if request.method == 'POST':

        data = load_data()

        course_id = max(
            [c['id'] for c in data['courses']],
            default=0
        ) + 1

        data['courses'].append({
            'id': course_id,
            'name': request.POST['name'],
            'students': []
        })

        save_data(data)

        return redirect('courses')

    return render(request, 'records/courses.html', {
        'courses': load_data()['courses'],
        'students': load_data()['students']
    })


def courses(request):

    data = load_data()

    return render(request, 'records/courses.html', {
        'courses': data['courses'],
        'students': data['students']
    })


def enroll_student(request):

    if request.method == 'POST':

        data = load_data()

        student_id = int(request.POST['student'])
        course_id = int(request.POST['course'])

        for student in data['students']:

            if student['id'] == student_id:

                for course in data['courses']:

                    if course['id'] == course_id:

                        if course_id not in student['courses']:
                            student['courses'].append(course_id)

                        if student_id not in course['students']:
                            course['students'].append(student_id)

        save_data(data)

    return redirect('courses')