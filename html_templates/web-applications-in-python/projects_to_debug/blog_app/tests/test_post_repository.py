import pytest
from lib.post_repository import PostRepository
from lib.post import Post

"""
When we call PostRepository#all
We get an empty list
"""
def test_get_all_records():
    repository = PostRepository()
    posts = repository.all()

    assert posts == []

"""
When we call PostRepository#create
We see the post reflected in #all
"""
def test_create_record():
    repository = PostRepository()
    post = Post(None, "Test Title", "Test Content")
    created_post = repository.create(post)
    assert created_post == Post(1, "Test Title", "Test Content")

    result = repository.all()
    assert result == [
        Post(1, "Test Title", "Test Content")
    ]

"""
When we call PostRepository#all_by_tag
We see the tag reflected in #all_by_tag
"""
def test_all_by_tag():
    repository = PostRepository()
    post = Post(None, "Test Title", "Test Content", ['sports', 'test'])
    post2 = Post(None, "Test Title2", "Test Content2", ['sports', 'football'])
    repository.create(post)
    repository.create(post2)
    result = repository.all_by_tag("test")
    assert result == [Post(1, "Test Title", "Test Content", ['sports', 'test'])] 
    result2 = repository.all_by_tag("football")
    assert result2 == [Post(2, "Test Title2", "Test Content2", ['sports', 'football'])]

