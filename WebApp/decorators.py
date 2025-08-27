from django.shortcuts import redirect
from functools import wraps

def session_login_required(fun):
    @wraps(fun)
    def wrapper(request,*args,**kwargs):
        if 'Username' not in request.session:
            return redirect('/')
        return fun(request,*args,**kwargs)
    return wrapper