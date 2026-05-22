from database.db import get_connection

def create_blog(data):
    conn = get_connection()
    cursor = conn.cursor()

    query = """
        INSERT INTO blogs
        (title, content, category_id, author_role, author_id, status, slug, thumbnail)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
    """

    values = (
    data.get('title'),
    data.get('content'),
    data.get('category_id'),
    data.get('author_role'),
    data.get('author_id'),
    data.get('status'),
    data.get('slug'),
    data.get('thumbnail')
)

    cursor.execute(query, values)
    conn.commit()

    blog_id = cursor.lastrowid

    cursor.close()
    conn.close()

    return blog_id


def get_all_blogs(limit, offset):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    query = "SELECT * FROM blogs LIMIT %s OFFSET %s"
    cursor.execute(query, (limit, offset))

    result = cursor.fetchall()

    cursor.close()
    conn.close()

    return result


def get_blog_by_id(blog_id):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    query = "SELECT * FROM blogs WHERE id = %s"
    cursor.execute(query, (blog_id,))

    result = cursor.fetchone()

    cursor.close()
    conn.close()

    return result


def update_blog(blog_id, data):
    conn = get_connection()
    cursor = conn.cursor()

    query = """
        UPDATE blogs
        SET title=%s, content=%s, category_id=%s, status=%s
        WHERE id=%s
    """

    values = (
        data.get('title'),
        data.get('content'),
        data.get('category_id'),
        data.get('status'),
        blog_id
    )

    cursor.execute(query, values)
    conn.commit()

    cursor.close()
    conn.close()


def delete_blog(blog_id):
    conn = get_connection()
    cursor = conn.cursor()

    query = "DELETE FROM blogs WHERE id = %s"
    cursor.execute(query, (blog_id,))

    conn.commit()

    cursor.close()
    conn.close()