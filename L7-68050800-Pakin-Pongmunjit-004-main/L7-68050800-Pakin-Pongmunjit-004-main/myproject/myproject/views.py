from django.shortcuts import render

# หน้าแรกสุด (127.0.0.1:8000)
def home(request):
    return render(request, 'employee_form.html') # ตรวจสอบชื่อไฟล์ให้ตรงกับในเครื่อง

# หน้าแบบฟอร์มประชากร
def population_form(request):
    return render(request, 'form.html')

# หน้าติดต่อเรา (ที่มีชื่อคุณ)
def contact_page(request):
    return render(request, 'contact.html')