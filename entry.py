class Entry():
    def __init__(self, unique_id, title, content, tags, created_at):
        self.unique_id = unique_id
        self.title = title
        self.content = content
        self.tags = tags
        self.created_at = created_at

    def to_dict(self):
        return {
            "unique_id": self.unique_id,
            "title": self.title,
            "content": self.content,
            "tags": self.tags,
            "created_at": self.created_at
        }