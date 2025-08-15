"""
URL configuration for LEGACY project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""

from django.contrib import admin
from django.urls import path
from .views import *

urlpatterns = [
    # path("admin/", admin.site.urls),



    path("", home),



    path("Math/", math , name='math'),
    path("Math/Basic-Math/", basic_math , name='basic-math'),
    path("Math/Trigonometry/", trigonometry , name='trigonometry'),
    path("Math/Matrices/", matrices , name='matrices'),
    path("Math/Combination/", combination , name='combination'),
    path("Math/Permutation/", permutation , name='permutation'),
    path("Math/Factorize/", factorize , name='factorize'),
    path("Math/Quadratic-Equation/", quadratic_equation , name='quadratic-equation'),
    path("Math/Discriminant/", discriminant , name='discriminant'),
    path("Math/Graph/", graph , name='graph'),
    path("Math/Complex-Numbers/", complex_numbers , name='complex-numbers'),
    path("Math/Factorial/", factorial , name='factorial'),
    path("Math/Bionomial-Theorem/", bionomial_theorem , name='bionomial-theorem'),
    path("Math/Vector/", vector , name='vector'),
    path('Math/Series/', series, name='series'),



    path("Legacy/", Legacy , name='Legacy'),
    path('process-query/', process_query, name='process_query'),


    path('Commands/', commands , name='commands'),
]
