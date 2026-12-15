from django.urls import path

from.views import ProductListCreateView,ProductRetrieveUpdateDeleteView

urlpatterns=[

    path('products/',ProductListCreateView.as_view()),

    path('products/<int:id>/',ProductRetrieveUpdateDeleteView.as_view()),
]