# you need to install all these in your terminal
# pip install streamlit
# pip install scikit-learn
# pip install python-docx
# pip install PyPDF2


import streamlit as st
import pickle
import docx  
import PyPDF2  
import re
import nltk

nltk.download('punkt')
nltk.download('stopwords')




clf = pickle.load(open('clf.pkl', 'rb'))  
tfidf = pickle.load(open('tfidf.pkl', 'rb'))  

def cleanResume(resume_text):
    cleanText = re.sub('http\S+\s', ' ', txt)
    cleanText = re.sub('RT|cc', ' ', cleanText)
    cleanText = re.sub('#\S+\s', ' ', cleanText)
    cleanText = re.sub('@\S+', '  ', cleanText)
    cleanText = re.sub('[%s]' % re.escape("""!"#$%&'()*+,-./:;<=>?@[\]^_`{|}~"""), ' ', cleanText)
    cleanText = re.sub(r'[^\x00-\x7f]', ' ', cleanText)
    cleanText = re.sub('\s+', ' ', cleanText)
    return clean_text

def main():
    st.title("Resume Screening App")
    uploaded_file=st.file_uploader('Upload Resume',type=['txt','pdf'])
    
    
    if uploaded_file is not None:
        try:
            resume_bytes = uploaded_file.read()
            resume_text= resume_bytes.decode('utf-8')
        except UnicodeDecodeError:
            resume_text = resume_bytes.decode('latin-1')

        cleaned_resume=(resume_text)
        input_featrures=tfidf.transform([cleaned_resume])
        prediction_id=clf.predict(input_featrures)[0]
        category_mapping={
                15: "Java Developer",
                23: "Testing",
                8: "DevOps Engineer",
                20: "Python Developer",
                24: "Web Designing",
                12: "HR",
                13: "Hadoop",
                3: "Sales",
                10: "Data Science",
                18: "Mechanical Engineer",
                6: "ETL Developer",
                22: "Blockchain",
                16: "Operations Manager",
                1: "Arts",
                7: "Database",
                11: "Health and fitness",
                14: "PMO",
                19: "Electrical Engineering",
                4: "Business Analyst",
                9: "DotNet Developer",
                2: "Automation Testing",
                17: "Network Security Engineer",
                21: "Civil Engineer",
                5: "SAP Developer",
                0: "Advocate",


            }
        category_name=category_mapping.get(prediction_id,'Unknown')
        st.write("predicted category is :",category_name)
        


if __name__=="__main__":
    main()
