
from flask import Flask, render_template_string

app = Flask(__name__)

# Sample global temperature data for demonstration
temperature_data = [
    {"year": 2019, "region": "Asia", "temperature": 25.4},
    {"year": 2020, "region": "Europe", "temperature": 12.8},
    {"year": 2021, "region": "Africa", "temperature": 27.2},
    {"year": 2022, "region": "North America", "temperature": 10.5},
    {"year": 2023, "region": "South America", "temperature": 22.6},
    {"year": 2024, "region": "Oceania", "temperature": 21.3}
]

HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>Global Temperature Dashboard</title>
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <style>
        body {
            font-family: Arial, sans-serif;
            background: #f1f5f9;
            margin: 0;
            color: #1e293b;
        }
        header {
            background: #12345a;
            color: white;
            padding: 25px;
            text-align: center;
        }
        .container {
            max-width: 1000px;
            margin: 30px auto;
            padding: 20px;
        }
        .cards {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(180px, 1fr));
            gap: 15px;
        }
        .card {
            background: white;
            padding: 22px;
            border-radius: 10px;
            box-shadow: 0 2px 8px #0001;
        }
        .card h2 {
            color: #2563eb;
            font-size: 28px;
        }
        table {
            width: 100%;
            border-collapse: collapse;
            background: white;
            margin-top: 25px;
            border-radius: 10px;
            overflow: hidden;
        }
        th, td {
            padding: 15px;
            text-align: left;
            border-bottom: 1px solid #e2e8f0;
        }
        th {
            background: #dbeafe;
        }
        .bar {
            background: #2563eb;
            height: 18px;
            border-radius: 5px;
            margin: 10px 0;
        }
        footer {
            text-align: center;
            padding: 25px;
            color: #64748b;
        }
    </style>
</head>
<body>

<header>
    <h1>Global Temperature Dashboard</h1>
    <p>Applied Cloud Computing - PaaS Assignment</p>
</header>

<div class="container">

    <h2>Temperature Overview</h2>

    <div class="cards">
        <div class="card">
            <p>Regions Recorded</p>
            <h2>{{ count }}</h2>
        </div>
        <div class="card">
            <p>Average Temperature</p>
            <h2>{{ average }}°C</h2>
        </div>
        <div class="card">
            <p>Latest Data Year</p>
            <h2>2024</h2>
        </div>
    </div>

    <h2>Regional Temperature Records</h2>

    <table>
        <tr>
            <th>Year</th>
            <th>Region</th>
            <th>Temperature</th>
        </tr>

        {% for item in data %}
        <tr>
            <td>{{ item.year }}</td>
            <td>{{ item.region }}</td>
            <td>{{ item.temperature }}°C</td>
        </tr>
        {% endfor %}
    </table>

    <h2>Temperature Comparison</h2>

    {% for item in data %}
        <p><strong>{{ item.region }}</strong> - {{ item.temperature }}°C</p>
        <div class="bar"
             style="width: {{ item.temperature / 30 * 100 }}%">
        </div>
    {% endfor %}

</div>

<footer>
    <p>Developed using Python Flask | Hosted on a PaaS Platform</p>
    <p>Sample data for educational demonstration only.</p>
    <p>Student: Rajeev Rajput | BCA 4th Semester</p>
</footer>

</body>
</html>
"""

@app.route("/")
def home():
    average = round(
        sum(item["temperature"] for item in temperature_data)
        / len(temperature_data), 2
    )

    return render_template_string(
        HTML,
        data=temperature_data,
        count=len(temperature_data),
        average=average
    )

if __name__ == "__main__":
    app.run()
