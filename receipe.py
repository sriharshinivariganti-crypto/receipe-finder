from flask import Flask, jsonify, request, render_template_string

app = Flask(__name__)

# Sample recipe data
recipes = [
    {"name": "Tomato Rice"},
    {"name":"egg noodles"},
    {"name":"veg noodles"},
    {"name":"chicken noodles"},
    {"name": "Chicken Curry"},
    {"name": "Egg Fried Rice"},
    {"name": "Paneer Butter Masala"},
    {"name": "Veg Biryani"},
    {"name":"chicken biryani"},
    {"name":"mutton biryani"},
    {"name":"choclate icecream"},
    {"name":"vanilla icecream"},
    {"name":"choclate brownie icecream"},
    {"name":"mangodelight icecream"},
    {"name":"biscoff icecream"},
    {"name":"butterscotch icecream"},

]



# HTML + CSS + JS inside Python
html_page = """
<!DOCTYPE html>
<html>
<head>
    <title>Recipe Finder</title>

    <style>
        body {
            font-family: Arial;
            text-align: center;
        }

        input {
            padding: 10px;
            width: 250px;
        }

        button {
            padding: 10px;
        }

        .recipe {
            margin: 10px;
            padding: 10px;
            border: 1px solid #ccc;
        }
    </style>
</head>

<body>

<h2>Recipe Finder</h2>

<input type="text" id="search" placeholder="Enter ingredient">
<button onclick="getRecipes()">Search</button>

<div id="results"></div>

<script>
async function getRecipes() {
    let query = document.getElementById("search").value;

    let res = await fetch(`/recipes?q=${query}`);
    let data = await res.json();

    let output = "";

    data.forEach(r => {
        output += `
            <div class="recipe">
                <h3>${r.name}</h3>
            </div>
        `;
    });

    document.getElementById("results").innerHTML = output;
}
</script>

</body>
</html>
"""

@app.route('/')
def home():
    return render_template_string(html_page)

@app.route('/recipes')
def get_recipes():
    query = request.args.get('q', '').lower()
    filtered = [r for r in recipes if query in r['name'].lower()]
    return jsonify(filtered)

if __name__ == '__main__':
    app.run(debug=True)

