from flask import Flask, request, redirect, render_template
import string, random

app = Flask(__name__)

# Store short code -> original URL
url_mapping = {}

def generate_short_code(length=6):
    characters = string.ascii_letters + string.digits
    return ''.join(random.choice(characters) for _ in range(length))

@app.route('/', methods=['GET', 'POST'])
def index():
    message = None
    short_url = None

    if request.method == 'POST':
        original_url = request.form.get('url')
        custom_code = request.form.get('custom_code').strip()

        if custom_code:
            if custom_code in url_mapping:
                message = f"The code '{custom_code}' is already taken. Please choose another."
            else:
                short_code = custom_code
        else:
            short_code = generate_short_code()
            while short_code in url_mapping:
                short_code = generate_short_code()

        if not message:
            url_mapping[short_code] = original_url
            short_url = request.host_url + short_code

    return render_template('index.html', message=message, short_url=short_url)

@app.route('/<short_code>')
def redirect_url(short_code):
    original_url = url_mapping.get(short_code)
    if original_url:
        return redirect(original_url)
    return "URL not found", 404

if __name__ == '__main__':
    app.run(debug=True, port=5000)
