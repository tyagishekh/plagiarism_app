import streamlit as st
import requests

st.title("Plagiarism Detection App")

st.markdown("Upload original and submitted text files to check for plagiarism.")

original_file = st.file_uploader("Upload Original File", type=["txt"])
submission_file = st.file_uploader("Upload Submission File", type=["txt"])

if st.button("Check Plagiarism") and original_file and submission_file:
    with st.spinner ("Checking for plagiarism..."):
        files = {
        'original': original_file,
        'submission': submission_file
    }
    try:
        response = requests.post("http://kong:8000/plagiarism/check_plagiarism", files=files)
        if response.status_code == 200:
            data=response.json()
            st.metric("Similarity Score",f"{data['similarity_score']*100:.2f}%")
            st.metric("Plagiarism Probability", f"{data['plagiarism_probability']*100:.2f}%")
            st.success("Plagiarism detected" if data["is_plagiarized"] else "No plagiarism detected")

            st.markdown("### Highlighted matches Original Text")
            st.markdown(data["highlighted_original"], unsafe_allow_html=True)

            st.markdown("### Highlighted matches in Submission Text")
            st.markdown(data["highlighted_submission"], unsafe_allow_html=True)
        else:
            st.error("Error in processing the request from Flask API.")
    except Exception as e:
        st.error(f"Connection failed: {e}")