import streamlit as st
import pandas as pd
import plotly.graph_objects as go
from datetime import datetime

# ============================================
# PAGE CONFIGURATION
# ============================================
st.set_page_config(
    page_title="Student Grade Calculator",
    page_icon="🎓",
    layout="wide"
)

# ============================================
# CUSTOM CSS STYLING
# ============================================
st.markdown("""
    <style>
    .main {
        background-color: #f0f2f6;
    }
    .stButton>button {
        width: 100%;
        background-color: #4CAF50;
        color: white;
        height: 50px;
        border-radius: 10px;
        font-size: 18px;
        font-weight: bold;
    }
    .report-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 30px;
        border-radius: 15px;
        color: white;
        box-shadow: 0 10px 30px rgba(0,0,0,0.3);
    }
    .metric-card {
        background-color: white;
        padding: 20px;
        border-radius: 10px;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
        text-align: center;
    }
    </style>
""", unsafe_allow_html=True)

# ============================================
# HELPER FUNCTIONS
# ============================================

def calculate_grade(score):
    """Calculate letter grade based on score"""
    if score >= 90:
        return 'A', '🟢'
    elif score >= 80:
        return 'B', '🟡'
    elif score >= 70:
        return 'C', '🟠'
    elif score >= 60:
        return 'D', '🟤'
    else:
        return 'F', '🔴'

def get_result_status(percentage):
    """Determine pass/fail status"""
    if percentage >= 60:
        return "PASS ✅", "success"
    else:
        return "FAIL ❌", "error"

# ============================================
# MAIN APP TITLE
# ============================================
st.markdown("<h1 style='text-align: center; color: #667eea;'>🎓 STUDENT GRADE CALCULATOR & REPORT CARD</h1>", 
            unsafe_allow_html=True)
st.markdown("<hr style='border: 2px solid #667eea;'>", unsafe_allow_html=True)

# ============================================
# STUDENT INFORMATION SECTION
# ============================================
st.markdown("## 📋 Student Information")

col1, col2, col3 = st.columns(3)

with col1:
    student_name = st.text_input(
        "Student Name",
        placeholder="Enter full name",
        help="Enter the student's full name"
    )

with col2:
    student_id = st.text_input(
        "Student ID",
        placeholder="e.g., ST2024001",
        help="Enter unique student ID"
    )

with col3:
    class_name = st.radio(
        "Class",
        options=["10th", "11th", "12th"],
        horizontal=True
    )

st.markdown("<br>", unsafe_allow_html=True)

# ============================================
# SUBJECTS AND SCORES SECTION
# ============================================
st.markdown("## 📚 Enter Subject Scores")
st.info("💡 Use the sliders to enter marks for each subject (out of 100)")

# Define subjects
subjects = {
    "Mathematics": "📐",
    "Science": "🔬",
    "English": "📖",
    "History": "📜",
    "Computer Science": "💻"
}

# Create two columns for sliders
col1, col2 = st.columns(2)

scores = {}
slider_index = 0

for subject, icon in subjects.items():
    # Alternate between columns
    with col1 if slider_index % 2 == 0 else col2:
        scores[subject] = st.slider(
            f"{icon} {subject}",
            min_value=0,
            max_value=100,
            value=0,
            step=1,
            help=f"Enter marks for {subject}"
        )
    slider_index += 1

st.markdown("<br>", unsafe_allow_html=True)

# ============================================
# CALCULATE BUTTON
# ============================================
calculate_button = st.button("✅ Calculate Results & Generate Report Card", type="primary")

# ============================================
# RESULTS SECTION
# ============================================
if calculate_button:
    # Validation
    if not student_name or not student_id:
        st.error("⚠️ Please enter both Student Name and Student ID!")
    elif all(score == 0 for score in scores.values()):
        st.warning("⚠️ Please enter at least one subject score!")
    else:
        st.success("✅ Report Card Generated Successfully!")
        st.markdown("<br>", unsafe_allow_html=True)
        
        # ============================================
        # CALCULATIONS
        # ============================================
        total_score = sum(scores.values())
        max_score = len(scores) * 100
        percentage = (total_score / max_score) * 100
        overall_grade, grade_color = calculate_grade(percentage)
        result_status, status_type = get_result_status(percentage)
        
        # ============================================
        # METRICS DISPLAY
        # ============================================
        st.markdown("## 📊 Quick Statistics")
        metric_col1, metric_col2, metric_col3, metric_col4 = st.columns(4)
        
        with metric_col1:
            st.metric(
                label="Total Score",
                value=f"{total_score}/{max_score}",
                delta=f"{percentage:.1f}%"
            )
        
        with metric_col2:
            st.metric(
                label="Percentage",
                value=f"{percentage:.2f}%",
                delta="Pass" if percentage >= 60 else "Fail"
            )
        
        with metric_col3:
            st.metric(
                label="Overall Grade",
                value=overall_grade,
                delta=f"Average: {total_score/len(scores):.1f}"
            )
        
        with metric_col4:
            st.metric(
                label="Status",
                value=result_status.split()[0],
                delta=f"{len(scores)} Subjects"
            )
        
        st.markdown("<br>", unsafe_allow_html=True)
        
        # ============================================
        # REPORT CARD SECTION
        # ============================================
        st.markdown("## 📄 Detailed Report Card")
        
        # Create DataFrame for scores
        report_data = []
        for subject, score in scores.items():
            grade, color = calculate_grade(score)
            report_data.append({
                "Subject": subject,
                "Score": f"{score}/100",
                "Grade": f"{color} {grade}",
                "Percentage": f"{score}%"
            })
        
        df = pd.DataFrame(report_data)
        
        # Display report card in a styled container
        st.markdown(f"""
            <div class="report-card">
                <h2 style='text-align: center; margin-bottom: 20px;'>🎓 ACADEMIC REPORT CARD</h2>
                <div style='background-color: rgba(255,255,255,0.1); padding: 15px; border-radius: 10px; margin-bottom: 20px;'>
                    <p style='font-size: 18px; margin: 5px 0;'><strong>Student Name:</strong> {student_name.upper()}</p>
                    <p style='font-size: 18px; margin: 5px 0;'><strong>Student ID:</strong> {student_id}</p>
                    <p style='font-size: 18px; margin: 5px 0;'><strong>Class:</strong> {class_name}</p>
                    <p style='font-size: 18px; margin: 5px 0;'><strong>Date:</strong> {datetime.now().strftime('%B %d, %Y')}</p>
                </div>
            </div>
        """, unsafe_allow_html=True)
        
        st.markdown("<br>", unsafe_allow_html=True)
        
        # Display table
        st.dataframe(
            df,
            use_container_width=True,
            hide_index=True
        )
        
        st.markdown("<br>", unsafe_allow_html=True)
        
        # Summary section
        summary_col1, summary_col2 = st.columns(2)
        
        with summary_col1:
            st.markdown(f"""
                <div style='background-color: #e8f5e9; padding: 20px; border-radius: 10px; border-left: 5px solid #4caf50;'>
                    <h3 style='color: #2e7d32; margin-top: 0;'>📈 Performance Summary</h3>
                    <p style='font-size: 16px; color: #1b5e20;'><strong>Total Marks:</strong> {total_score}/{max_score}</p>
                    <p style='font-size: 16px; color: #1b5e20;'><strong>Percentage:</strong> {percentage:.2f}%</p>
                    <p style='font-size: 16px; color: #1b5e20;'><strong>Overall Grade:</strong> {overall_grade}</p>
                    <p style='font-size: 16px; color: #1b5e20;'><strong>Result:</strong> {result_status}</p>
                </div>
            """, unsafe_allow_html=True)
        
        with summary_col2:
            highest_subject = max(scores, key=scores.get)
            lowest_subject = min(scores, key=scores.get)
            
            st.markdown(f"""
                <div style='background-color: #e3f2fd; padding: 20px; border-radius: 10px; border-left: 5px solid #2196f3;'>
                    <h3 style='color: #1565c0; margin-top: 0;'>🎯 Subject Analysis</h3>
                    <p style='font-size: 16px; color: #0d47a1;'><strong>Average Score:</strong> {total_score/len(scores):.2f}</p>
                    <p style='font-size: 16px; color: #0d47a1;'><strong>Highest:</strong> {highest_subject} ({scores[highest_subject]})</p>
                    <p style='font-size: 16px; color: #0d47a1;'><strong>Lowest:</strong> {lowest_subject} ({scores[lowest_subject]})</p>
                    <p style='font-size: 16px; color: #0d47a1;'><strong>Subjects Passed:</strong> {sum(1 for s in scores.values() if s >= 60)}/{len(scores)}</p>
                </div>
            """, unsafe_allow_html=True)
        
        st.markdown("<br>", unsafe_allow_html=True)
        
        # ============================================
        # CHARTS SECTION
        # ============================================
        st.markdown("## 📈 Performance Visualization")
        
        chart_col1, chart_col2 = st.columns(2)
        
        with chart_col1:
            # Bar Chart
            fig_bar = go.Figure(data=[
                go.Bar(
                    x=list(subjects.keys()),
                    y=list(scores.values()),
                    text=list(scores.values()),
                    textposition='auto',
                    marker=dict(
                        color=list(scores.values()),
                        colorscale='Viridis',
                        showscale=True,
                        colorbar=dict(title="Score")
                    )
                )
            ])
            
            fig_bar.update_layout(
                title="Subject-wise Score Distribution",
                xaxis_title="Subjects",
                yaxis_title="Marks",
                yaxis=dict(range=[0, 100]),
                height=400,
                template="plotly_white"
            )
            
            st.plotly_chart(fig_bar, use_container_width=True)
        
        with chart_col2:
            # Pie Chart for Grade Distribution
            grade_counts = {}
            for score in scores.values():
                grade, _ = calculate_grade(score)
                grade_counts[grade] = grade_counts.get(grade, 0) + 1
            
            fig_pie = go.Figure(data=[
                go.Pie(
                    labels=list(grade_counts.keys()),
                    values=list(grade_counts.values()),
                    hole=0.4,
                    marker=dict(colors=['#4caf50', '#ffeb3b', '#ff9800', '#795548', '#f44336'])
                )
            ])
            
            fig_pie.update_layout(
                title="Grade Distribution",
                height=400,
                template="plotly_white"
            )
            
            st.plotly_chart(fig_pie, use_container_width=True)
        
        st.markdown("<br>", unsafe_allow_html=True)
        
        # ============================================
        # DOWNLOAD SECTION
        # ============================================
        st.markdown("## 📥 Download Report")
        
        # Prepare download data
        download_data = {
            "Student Name": [student_name],
            "Student ID": [student_id],
            "Class": [class_name],
            "Date": [datetime.now().strftime('%Y-%m-%d')],
            **{f"{subject} Score": [score] for subject, score in scores.items()},
            "Total Score": [total_score],
            "Max Score": [max_score],
            "Percentage": [f"{percentage:.2f}%"],
            "Overall Grade": [overall_grade],
            "Result": [result_status]
        }
        
        download_df = pd.DataFrame(download_data)
        csv = download_df.to_csv(index=False)
        
        col1, col2, col3 = st.columns([1, 1, 1])
        
        with col2:
            st.download_button(
                label="📥 Download Report as CSV",
                data=csv,
                file_name=f"report_card_{student_id}_{datetime.now().strftime('%Y%m%d')}.csv",
                mime="text/csv",
                use_container_width=True
            )

# ============================================
# FOOTER
# ============================================
st.markdown("<br><br>", unsafe_allow_html=True)
st.markdown("<hr style='border: 1px solid #ddd;'>", unsafe_allow_html=True)
st.markdown("""
    <div style='text-align: center; color: #666; padding: 20px;'>
        <p>🎓 Student Grade Calculator v1.0 | Built with Streamlit</p>
        <p>Made with ❤️ for Education</p>
    </div>
""", unsafe_allow_html=True)