from django.shortcuts import render
from blog.models import Post
from .serializers import PostSerializer
from rest_framework import generics

class PostList(generics.ListCreateAPIView):
    pass
class PostDetail(generics.RetrieveDestroyAPIView):
    pass

