from flask import request

from models.blog_model import (
    create_blog,
    get_all_blogs,
    get_blog_by_id,
    update_blog,
    delete_blog,
)

from utils.response import api_response
from services.slug_service import generate_slug
from services.pagination_service import paginate
from services.validation_service import validate_blog
from services.upload_service import save_thumbnail


# -------------------------
# CREATE BLOG
# -------------------------
def create_blog_controller():
    data = request.get_json()

    if not data:
        return api_response(False, ["Invalid JSON body"])

    errors = validate_blog(data)
    if errors:
        return api_response(False, errors)

    data['slug'] = generate_slug(data['title'])
    data['thumbnail'] = None   # REMOVE file upload for now

    blog_id = create_blog(data)

    return api_response(True, "Blog created successfully", {"blog_id": blog_id})



# -------------------------
# GET ALL BLOGS (PAGINATED)
# -------------------------
def get_blogs_controller():
    page = int(request.args.get('page', 1))
    limit = int(request.args.get('limit', 10))

    offset = paginate(page, limit)

    blogs = get_all_blogs(limit, offset)

    return api_response(True, "Blogs fetched successfully", blogs)


# -------------------------
# GET SINGLE BLOG
# -------------------------
def get_single_blog_controller(blog_id):
    blog = get_blog_by_id(blog_id)

    return api_response(True, "Blog fetched successfully", blog)


# -------------------------
# UPDATE BLOG
# -------------------------
def update_blog_controller(blog_id):
    # FIX: also JSON here
    data = request.get_json()

    if not data:
        return api_response(False, ["Invalid JSON body"])

    update_blog(blog_id, data)

    return api_response(True, "Blog updated successfully")


# -------------------------
# DELETE BLOG
# -------------------------
def delete_blog_controller(blog_id):
    delete_blog(blog_id)

    return api_response(True, "Blog deleted successfully")