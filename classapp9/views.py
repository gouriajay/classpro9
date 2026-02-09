from django.shortcuts import render

def student_list(request):
    students = ['Ammu', 'Akhil', 'Deepu']
    return render(request, 'classapp9/student_list.html', {
        'students': students
    })

def student_result(request, name):
    return render(request, 'classapp9/result.html', {
        'name': name
    })
