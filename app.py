import streamlit as st
import google.generativeai as genai
import os

st.set_page_config(page_title="Fishing SEO Multi-Translator", layout="wide")
st.title("🎣 Pro Fishing SEO Multi-Translator")

# Λήψη API Key από το σύστημα (Environment Variable)
api_key = os.getenv("GEMINI_API_KEY")

if api_key:
    try:
        genai.configure(api_key=api_key)
        # Χρήση του δωρεάν και γρήγορου μοντέλου Flash
        model = genai.GenerativeModel('gemini-1.5-flash')
        
        source_text = st.text_area("Ελληνικό κείμενο (π.χ. περιγραφή προϊόντος):", height=150)
        
        target_langs = st.multiselect(
            "Επίλεξε έως 3 Γλώσσες:",
            ["Αγγλικά", "Γερμανικά", "Γαλλικά", "Ισπανικά", "Ιταλικά", "Τουρκικά", "Ρουμάνικα"],
            default=["Αγγλικά", "Γαλλικά", "Ισπανικά"],
            max_selections=3
        )
        
        keywords = st.text_input("Keywords (π.χ. Westin, Shore Jigging):")

        if st.button("Μετάφραση σε όλες τις γλώσσες"):
            if source_text and target_langs:
                cols = st.columns(len(target_langs))
                for idx, lang in enumerate(target_langs):
                    with cols[idx]:
                        st.subheader(f"📍 {lang}")
                        status = st.empty()
                        status.info("⏳ Μεταφράζω...")
                        
                        prompt = f"""
                        Είσαι παγκόσμιος Fishing SEO Expert. Μετάφρασε στα {lang}: {source_text}.
                        Οδηγίες: 1. Χρησιμοποίησε ψαρευτική ορολογία. 2. ΜΗΝ μεταφράζεις όρους όπως Shore Jigging, Egi, Slow Pitch. 
                        3. Ενσωμάτωσε τα keywords: {keywords}. 4. Δώσε SEO Title και Meta Description.
                        """
                        try:
                            response = model.generate_content(prompt)
                            status.empty()
                            st.markdown(response.text)
                        except Exception as e:
                            status.error(f"Σφάλμα: {str(e)}")
            else:
                st.warning("Συμπλήρωσε κείμενο και γλώσσες.")
    except Exception as e:
        st.error(f"Σφάλμα: {e}")
else:
    st.info("Το API Key δεν βρέθηκε στις ρυθμίσεις του Cloud Run.")