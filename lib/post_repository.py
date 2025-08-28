from lib.post import Post


class PostRepository:
    def __init__(self, connection):
        self.connection = connection

    def all(self):
        rows = self.connection.execute("SELECT * FROM posts")
        posts = []
        for row in rows:
            item = Post(row["id"], row["title"], row["content"], row["views"])
            posts.append(item)
        return posts

    def find(self, post_id):
        rows = self.connection.execute("SELECT * FROM posts WHERE id = %s", [post_id])
        row = rows[0]
        return Post(row["id"], row["title"], row["content"], row["views"])
        
    def create(self):
        pass
    
    def delete(self):
        pass