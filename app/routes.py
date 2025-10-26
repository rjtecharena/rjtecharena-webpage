from flask import Blueprint, render_template

main = Blueprint('main', __name__)

@main.route('/')
def index():
    return render_template('index.html')

@main.route('/courses')
def courses():
    return render_template('courses.html')

@main.route('/software-delivery')
def software_delivery():
    return render_template('software_delivery.html')

@main.route('/contact')
def contact():
    return render_template('contact.html')