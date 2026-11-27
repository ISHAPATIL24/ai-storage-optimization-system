# 



import pandas as pd
import os
import plotly.express as px
from flask import Flask, render_template, request, send_file, jsonify
import joblib
from datetime import datetime
app = Flask(__name__)
BASE_DIR = os.path.dirname(
    os.path.abspath(__file__)
)
rf = joblib.load(
    os.path.join(
        BASE_DIR,
        'storage_tier_model.joblib'
    )
)
df = pd.read_csv(
    os.path.join(
        BASE_DIR,
        'storage_dataset.csv'
    )
)
total_files = len(df)
cold_files = len(
    df[df['storage_tier'] == 'Cold']
)
total_storage_mb = df['file_size_mb'].sum()

storage_tb = round(
    total_storage_mb / (1024 * 1024),
    2
)

tier_counts = (
    df['storage_tier']
    .value_counts()
    .reset_index()
)

tier_counts.columns = [
    'Storage Tier',
    'Count'
]

fig = px.pie(
    tier_counts,
    names='Storage Tier',
    values='Count',
    title='Storage Tier Distribution'
)

storage_chart = fig.to_html(
    full_html=False
)




monthly_savings = (
    df['file_size_mb'] * 0.08
).sum()

monthly_savings = round(
    monthly_savings,
    2
)

cost_data = pd.DataFrame({

    'Category': [
        'Current Cost',
        'Optimized Cost'
    ],

    'Amount': [
        monthly_savings / 0.8,
        (monthly_savings / 0.8) - monthly_savings
    ]

})

cost_fig = px.bar(
    cost_data,
    x='Category',
    y='Amount',
    title='Cost Analysis'
)
cost_chart = cost_fig.to_html(
    full_html=False
)
df['priority_score'] = (
    df['file_size_mb']
    * df['days_since_last_access']
) / (
    df['access_frequency'] + 1
)
archive_candidates = (
    df[df['storage_tier'] == 'Cold']
    .sort_values(
        by='priority_score',
        ascending=False
    )
    .head(5)
)

@app.route('/')
def home():

    return render_template(
    'index.html',
    total_files=total_files,
    cold_files=cold_files,
    storage_tb=storage_tb,
    monthly_savings=monthly_savings,
    storage_chart=storage_chart,
    cost_chart=cost_chart,
    archive_candidates=archive_candidates
)
def predict_storage_tier(
    file_size,
    access_frequency,
    days_since_last_access
):

    X = pd.DataFrame(
        [[file_size, access_frequency, days_since_last_access]],
        columns=[
            'file_size_mb',
            'access_frequency',
            'days_since_last_access'
        ]
    )

    return rf.predict(X)[0]


def get_recommendation(
    tier,
    file_size,
    access_frequency,
    days
):

    priority_score = (
        file_size * days
    ) / (access_frequency + 1)

    if tier == "Hot":
        recommendation = "Keep in Premium Storage"

    elif tier == "Warm":
        recommendation = "Keep in Standard Storage"

    else:

        if priority_score > 50000:
            recommendation = "Archive Immediately"

        else:
            recommendation = "Archive When Possible"

    return recommendation


def analyze_file(
    file_size,
    access_frequency,
    days_since_last_access
):

    tier = predict_storage_tier(
        file_size,
        access_frequency,
        days_since_last_access
    )

    recommendation = get_recommendation(
        tier,
        file_size,
        access_frequency,
        days_since_last_access
    )

    monthly_savings = file_size * (0.10 - 0.02)

    return {
        "Storage Tier": tier,
        "Recommendation": recommendation,
        "Estimated Monthly Savings": monthly_savings
    }
'''
@app.route('/predict', methods=['POST'])
def predict():

    file_size = int(
        request.form['file_size']
    )

    access_frequency = int(
        request.form['access_frequency']
    )

    days_since_last_access = int(
        request.form['days_since_last_access']
    )

    result = analyze_file(
        file_size,
        access_frequency,
        days_since_last_access
    )

    return render_template(
    'result.html',
    result=result
)
'''
@app.route('/upload', methods=['POST'])
def upload():

    uploaded_file = request.files['csv_file']

    df_uploaded = pd.read_csv(
        uploaded_file
    )

    df_uploaded['storage_tier'] = rf.predict(

        df_uploaded[
            [
                'file_size_mb',
                'access_frequency',
                'days_since_last_access'
            ]
        ]

    )

    total_files = len(df_uploaded)

    cold_files = len(
        df_uploaded[
            df_uploaded['storage_tier'] == 'Cold'
        ]
    )

    total_storage_mb = (
        df_uploaded['file_size_mb']
        .sum()
    )

    storage_tb = round(
        total_storage_mb / (1024 * 1024),
        2
    )
    monthly_savings = round(

    (
        df_uploaded['file_size_mb']
        * 0.08
    ).sum(),

    2

)

    analysis_time = datetime.now().strftime(
        "%d-%m-%Y %H:%M"
    )




    cost_data = pd.DataFrame({

        'Category': [
            'Current Cost',
            'Optimized Cost'
        ],

        'Amount': [
            monthly_savings / 0.8,
            (monthly_savings / 0.8) - monthly_savings
        ]

    })

    cost_fig = px.bar(

        cost_data,

        x='Category',

        y='Amount',

        title='Cost Analysis'

    )

    cost_chart = cost_fig.to_html(
        full_html=False
    )

    df_uploaded['priority_score'] = (
        df_uploaded['file_size_mb']
        *
        df_uploaded['days_since_last_access']
    ) / (
        df_uploaded['access_frequency'] + 1
    )

    archive_candidates = (
        df_uploaded[
            df_uploaded['storage_tier'] == 'Cold'
        ]
        .sort_values(
            by='priority_score',
            ascending=False
        )
        .head(10)
    )


    df_uploaded['recommendation'] = (
        df_uploaded['storage_tier']
        .apply(
            lambda x:
            "Archive Immediately"
            if x == "Cold"
            else "Keep Active"
        )
    )


    tier_counts = (
        df_uploaded['storage_tier']
        .value_counts()
        .reset_index()
    )

    tier_counts.columns = [
        'Storage Tier',
        'Count'
    ]

    fig = px.pie(
        tier_counts,
        names='Storage Tier',
        values='Count',
        title='Storage Tier Distribution'
    )

    storage_chart = fig.to_html(
        full_html=False
    )



    report_name = (
        'analysis_report.csv'
    )

    df_uploaded.to_csv(
        report_name,
        index=False
    )
    hot_files = len(
        df_uploaded[
            df_uploaded['storage_tier'] == 'Hot'
        ]
    )

    warm_files = len(
        df_uploaded[
            df_uploaded['storage_tier'] == 'Warm'
        ]
    )

    return render_template(

        'dashboard.html',

        total_files=total_files,

        cold_files=cold_files,

        storage_tb=storage_tb,

        monthly_savings=monthly_savings,

        storage_chart=storage_chart,

        archive_candidates=archive_candidates,

        cost_chart=cost_chart,

        hot_files=hot_files,
        warm_files=warm_files,
        analysis_time=analysis_time

    )

@app.route('/download')
def download():

    return send_file(
    os.path.join(
        BASE_DIR,
        'analysis_report.csv'
    ),
    as_attachment=True
)




# ---------------------------------------------------------------
# REST API  (returns JSON instead of HTML pages)
# ---------------------------------------------------------------
API_FIELDS = [
    'file_size_mb',
    'access_frequency',
    'days_since_last_access'
]


def parse_file_record(record):
    """Validate one file record. Returns (values, error_message)."""

    if not isinstance(record, dict):
        return None, "Each file must be a JSON object"

    missing = [f for f in API_FIELDS if f not in record]
    if missing:
        return None, f"Missing fields: {missing}"

    try:
        values = [float(record[f]) for f in API_FIELDS]
    except (TypeError, ValueError):
        return None, "All fields must be numbers"

    if any(v < 0 for v in values):
        return None, "Values cannot be negative"

    return values, None


def build_api_result(file_size, access_frequency, days):

    result = analyze_file(file_size, access_frequency, days)

    return {
        "storage_tier": str(result["Storage Tier"]),
        "recommendation": result["Recommendation"],
        "estimated_monthly_savings": round(
            float(result["Estimated Monthly Savings"]), 2
        )
    }


@app.route('/api/health', methods=['GET'])
def api_health():

    return jsonify({"status": "ok"}), 200


@app.route('/api/predict', methods=['POST'])
def api_predict():

    data = request.get_json(silent=True)

    if data is None:
        return jsonify({"error": "Please send a JSON body"}), 400

    values, error = parse_file_record(data)

    if error:
        return jsonify({"error": error}), 400

    return jsonify(build_api_result(*values)), 200


@app.route('/api/predict/batch', methods=['POST'])
def api_predict_batch():

    data = request.get_json(silent=True)

    if (
        not isinstance(data, dict)
        or not isinstance(data.get('files'), list)
    ):
        return jsonify({"error": "Send {'files': [ ... ]}"}), 400

    if len(data['files']) > 1000:
        return jsonify({"error": "Maximum 1000 files per request"}), 400

    results = []

    for i, record in enumerate(data['files']):

        values, error = parse_file_record(record)

        if error:
            results.append({"index": i, "error": error})
        else:
            item = build_api_result(*values)
            item["index"] = i
            results.append(item)

    return jsonify({"results": results}), 200


@app.errorhandler(404)
def not_found(e):

    if request.path.startswith('/api/'):
        return jsonify({"error": "Endpoint not found"}), 404

    return e


@app.errorhandler(405)
def method_not_allowed(e):

    if request.path.startswith('/api/'):
        return jsonify({"error": "Method not allowed"}), 405

    return e


if __name__ == '__main__':
    app.run(
        host='0.0.0.0',
        port=int(os.environ.get('PORT', 5000)),
        debug=os.environ.get('FLASK_DEBUG') == '1'
    )
