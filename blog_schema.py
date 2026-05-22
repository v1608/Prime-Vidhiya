blog_schema_sql = """
CREATE TABLE categories (
    id INT PRIMARY KEY AUTO_INCREMENT,
    name VARCHAR(100) UNIQUE NOT NULL
);

CREATE TABLE tags (
    id INT PRIMARY KEY AUTO_INCREMENT,
    name VARCHAR(100) UNIQUE NOT NULL
);

CREATE TABLE blogs (
    id INT PRIMARY KEY AUTO_INCREMENT,
    title VARCHAR(255) NOT NULL,
    slug VARCHAR(255) UNIQUE NOT NULL,
    content LONGTEXT NOT NULL,
    thumbnail VARCHAR(255),
    category_id INT,
    author_role ENUM('teacher', 'student'),
    author_id INT,
    status ENUM('draft', 'published', 'unpublished') DEFAULT 'draft',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,

    FOREIGN KEY (category_id)
    REFERENCES categories(id)
);

CREATE TABLE blog_tags (
    blog_id INT,
    tag_id INT,

    PRIMARY KEY(blog_id, tag_id),

    FOREIGN KEY (blog_id)
    REFERENCES blogs(id),

    FOREIGN KEY (tag_id)
    REFERENCES tags(id)
);
"""