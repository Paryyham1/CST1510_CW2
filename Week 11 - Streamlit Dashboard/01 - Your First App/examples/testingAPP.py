import streamlit as st
import pandas as pd 
import bcrypt 





st.title("Light souls")
st.header("Welcome to Light souls")
st.write("this app monitors real data of the souls")

st.markdown("**bold**, *Garamond*, and `code` all work here")

st.write("It handles text, numbers,")
st.write({"repos": 4, "flagged": 1})
st.write([1, 2, 3])

st.write("This line...")
st.write("...souls after souls after souls.")

st.write("A status page anyone on the team can check, not just you.") 

name = st.text_input("Your name")
count = st.slider("Threshold", 0, 100, 50)
choice = st.selectbox("Type", ["router", "switch", "access point"])

st.write(f"You picked: {choice}")
st.write(f"Threshold is {count}")

if st.button("scan for Lightness"):
    st.write("Scanning the ...")

if "count" not in st.session_state:
    st.session_state.count = 0

if st.button("Add one"):
    st.session_state.count += 1

st.write("Total clicks:", st.session_state.count)


df = pd.DataFrame({
    "name": ["Router-A", "Switch-1", "AP-Lobby"],
    "open_issues": [12, 3, 0],
    "status": ["WARNING", "OK", "OK"],
})

st.dataframe(df)

st.table(df.head(2))

st.metric("Devices online", 11, delta=-1)

st.success("all of system of souls is normal")
st.warning("the device need more lightness")
st.error("Firewall unreachable")