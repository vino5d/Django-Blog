from django.shortcuts import render,redirect
from django.http import HttpResponse
from django.urls import reverse
from .models import Post
from django.http import Http404 
from django.core.paginator import Paginator
from .forms import ContactForm
import logging








# Create your views here.

# it will show output 
#static posts data 
# posts=[
#         {'id':1, 'title':'post1' , 'content':'content of post1'} ,
#         {'id':2, 'title':'post2' , 'content':'content of post2'} ,
#         {'id':3, 'title':'post3' , 'content':'content of post3'} ,
#         {'id':4, 'title':'post4' , 'content':'content of post4'} ,  
#     ]

def index(request):
    blog_title="Latest post"


    #getting data by post model 
    all_posts=Post.objects.all()

    #paginate
    paginator = Paginator(all_posts,5)
    page_number=request.GET.get('page')
    page_obj=paginator.get_page(page_number)
    return render(request,'blog/index.html',{'blog_title':blog_title ,'page_obj':page_obj} ) 


def detail(request, slug):
    #static data
    #post = next((item for item in posts if item['id'] == int(post_id)),None)
    try:
        #getting data from models by post id
         post= Post.objects.get(slug=slug)
         related_posts=Post.objects.filter(category=post.category).exclude(pk=post.id) 
    except Post.DoesNotExist:
      raise Http404("Post does not exists")
    return render(request,'blog/detail.html',{'post':post , 'related_posts': related_posts})


def old_url_redirect(request):
    return redirect(reverse('blog:new_page_url'))   #Redirect concept (change url name)
                                                     # Reverse named url


def new_url_view(request):
    return HttpResponse("This is new Url")


def contact_view(request):
     print("reached contact view")
     if request.method == 'POST':
         name= request.POST.get('name')
         email= request.POST.get('email')
         message= request.POST.get('message')
         form =ContactForm(request.POST)
         if form.is_valid():
           logger= logging.getLogger('TESTING')
           success_message="Your email has been sent!"
           return render(request,'blog/contact.html', {'form':form,'success_message':success_message})
           print(f"POST DATA is {form.cleaned_data['name']} {form.cleaned_data['email']} {form.cleaned_data['message']}")
         else:
            print('Form validation failure')

            return render(request,'blog/contact.html',{'form':form,'name':name,'email':email,'message':message}) 
         
     return render(request,'blog/contact.html') 

 
def about_view(request):
    return render(request,'blog/about.html') 

   