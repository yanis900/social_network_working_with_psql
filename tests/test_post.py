from lib.post import Post

def test_post_constructs():
    post = Post(1, 'Title', 'Content', 10)
    assert post.id == 1
    assert post.title == 'Title' 
    assert post.content == 'Content'
    assert post.views == 10
    
def test_posts_are_equal():
    post1 = Post(1, 'Title', 'Content', 10)
    post2 = Post(1, 'Title', 'Content', 10)
    assert post1 == post2
    
def test_post_formats_nicely():
    post = Post(1, 'Title', 'Content', 10)
    assert str(post) == "Post(1, Title, Content, 10)"