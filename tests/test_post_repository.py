from lib.post_repository import PostRepository
from lib.database_connection import DatabaseConnection
from lib.post import Post

def test_get_all_records(db_connection):
    db_connection.seed("seeds/social_network.sql")
    repo = PostRepository(db_connection)
    posts = repo.all()

    assert posts == [
        Post(1, "Welcome to Our Blog", "This is the first post of the blog.", 150),
        Post(2, "Tech Trends 2025", "An overview of technology trends to watch in 2025.", 340),
        Post(3, "Healthy Living Tips", "Some useful tips for a healthy lifestyle.", 220),
    ]


def test_get_single_record(db_connection):
    db_connection.seed("seeds/social_network.sql")
    repo = PostRepository(db_connection)
    post = repo.find(1)
    assert post == Post(1, "Welcome to Our Blog", "This is the first post of the blog.", 150)


def test_create_record():
    pass


def test_delete_record():
    pass
