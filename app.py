from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/convert", methods=["POST"])
def convert():
    try:
        data = request.get_json()
        temperature = float(data["temperature"])
        conversion_type = data["conversion"]

        if conversion_type == "c_to_f":
            result = (temperature * 9/5) + 32
            result_str = f"{temperature}°C = {result:.2f}°F"
        elif conversion_type == "f_to_c":
            result = (temperature - 32) * 5/9
            result_str = f"{temperature}°F = {result:.2f}°C"
        elif conversion_type == "c_to_k":
            result = temperature + 273.15
            result_str = f"{temperature}°C = {result:.2f}K"
        elif conversion_type == "k_to_c":
            result = temperature - 273.15
            result_str = f"{temperature}K = {result:.2f}°C"
        else:
            result_str = "Invalid conversion type."

    except ValueError:
        result_str = "Please enter a valid number."

    return jsonify({"result": result_str})


if __name__ == "__main__":
    app.run(debug=True)
