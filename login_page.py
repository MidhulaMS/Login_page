# Design and develop a login page using streamlit where: 
#    It shold contain a title called login page.
#    It should contain two input field one is for email and another is for password.
#    Write below the input fields there must be a button called login.
#    Once the user clicks on the button after entering the credentials it should show login successful.
#    If the credentials are right else it must show an error msg if the credentials are wrong
#    If the user doesn't provide any input then the application must show a warning msg
#      Hint:
#          It must be done with using array of python dictionaries in which the keys are email and password



import streamlit as st
st.title("Login Page")
email = st.text_input("Enter your email")
password = st.text_input("Enter your password")
submit = st.button("Login")
db = [{"email" : "aryaarunrema@gmail.com" ,"password" : "arya@123"},{"email" : "eshaeshu@gmail.com", "password" : "esha@123"},{"email" : "midhulamidhu@gmail.com", "password" : "midhula@123"}]
if submit :
    if  email == "" or password == "" :
        st.error("Please enter all input fields")
    else :
        login_success = False


        for client in db :
            if client["email"] == email and client["password"] == password:
                login_success = True
                break

        if login_success :
            st.success("Login Successfull")
        else :
            st.error("Login Failed")