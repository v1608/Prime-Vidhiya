from flask import Blueprint
from controllers.blog_controller import *

blog_bp = Blueprint('blog_bp', __name__)


@blog_bp.route('/blogs', methods=['POST'])
def create_blog_route():
    return create_blog_controller()


@blog_bp.route('/blogs', methods=['GET'])
def get_blogs_route():
    return get_blogs_controller()


@blog_bp.route('/blogs/<int:blog_id>', methods=['GET'])
def get_single_blog_route(blog_id):
    return get_single_blog_controller(blog_id)


@blog_bp.route('/blogs/<int:blog_id>', methods=['PUT'])
def update_blog_route(blog_id):
    return update_blog_controller(blog_id)


@blog_bp.route('/blogs/<int:blog_id>', methods=['DELETE'])
def delete_blog_route(blog_id):
    return delete_blog_controller(blog_id)