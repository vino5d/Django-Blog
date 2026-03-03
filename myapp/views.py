from django.shortcuts import render

# custom 404 page
def custom_page_not_found(request,exception):
    return render(request, '404.html', status=404) 