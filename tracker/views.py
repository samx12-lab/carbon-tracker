from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
import math

import pandas as pd
from sklearn.tree import DecisionTreeRegressor


# =========================================================
# DECISION TREE CARBON MODEL
# =========================================================

data = {
    "electricity": [
        50, 75, 100, 125, 150,
        175, 200, 225, 250, 300,
        350, 400, 450, 500, 600
    ],

    "petrol": [
        5, 10, 15, 20, 25,
        30, 35, 40, 45, 50,
        55, 60, 70, 80, 100
    ],

    "lpg": [
        2, 3, 4, 5, 6,
        7, 8, 9, 10, 11,
        12, 13, 14, 15, 18
    ],

    "waste": [
        2, 3, 4, 5, 6,
        7, 8, 9, 10, 12,
        14, 16, 18, 20, 25
    ]
}

df = pd.DataFrame(data)


# Calculate emission
df["emission"] = (
    df["electricity"] * 0.7
    + df["petrol"] * 2.31
    + df["lpg"] * 3.0
    + df["waste"] * 0.5
)


# Input features
X = df[
    [
        "electricity",
        "petrol",
        "lpg",
        "waste"
    ]
]


# Target
y = df["emission"]


# Create Decision Tree
model = DecisionTreeRegressor(
    max_depth=6,
    random_state=42
)


# Train model
model.fit(X, y)


# =========================================================
# SIGN UP
# =========================================================

def signup(request):

    if request.method == "POST":

        name = request.POST.get("name")
        email = request.POST.get("email")
        password = request.POST.get("password")
        confirm_password = request.POST.get("confirm_password")


        # Check passwords
        if password != confirm_password:

            return render(
                request,
                "signup.html",
                {
                    "error": "Passwords do not match."
                }
            )


        # Check existing user
        if User.objects.filter(username=email).exists():

            return render(
                request,
                "signup.html",
                {
                    "error": "An account with this email already exists."
                }
            )


        # Create user
        user = User.objects.create_user(
            username=email,
            email=email,
            password=password
        )


        user.first_name = name
        user.save()


        return render(
            request,
            "signup.html",
            {
                "success": "Account created successfully!"
            }
        )


    return render(request, "signup.html")


# =========================================================
# LOGIN
# =========================================================

def user_login(request):

    if request.method == "POST":

        email = request.POST.get("email")
        password = request.POST.get("password")


        user = authenticate(
            request,
            username=email,
            password=password
        )


        if user is not None:

            login(request, user)

            return redirect("/home/")


        return render(
            request,
            "login.html",
            {
                "error": "Invalid email or password."
            }
        )


    return render(request, "login.html")


# =========================================================
# LOGOUT
# =========================================================

def user_logout(request):
    logout(request)
    return redirect("login")


# =========================================================
# HOME
# =========================================================

@login_required
def home(request):

    return render(
        request,
        "home.html"
    )


# =========================================================
# INDIVIDUAL CARBON CALCULATOR
# =========================================================

@login_required
def individual(request):

    if request.method == "POST":

        try:

            # Get values from HTML form
            electricity = float(
                request.POST.get("electricity")
            )

            petrol = float(
                request.POST.get("petrol")
            )

            lpg = float(
                request.POST.get("lpg")
            )

            waste = float(
                request.POST.get("waste")
            )


            # Check negative values
            if (
                not all(math.isfinite(value) for value in (electricity, petrol, lpg, waste))
                or electricity < 0
                or petrol < 0
                or lpg < 0
                or waste < 0
            ): 

                return render(
                    request,
                    "individual.html",
                    {
                        "error": "Values must be finite numbers and cannot be negative."
                    }
                )


            # Create DataFrame for prediction
            user_data = pd.DataFrame({

                "electricity": [electricity],

                "petrol": [petrol],

                "lpg": [lpg],

                "waste": [waste]

            })


            # Decision Tree prediction
            prediction = model.predict(user_data)[0]


            # Monthly → yearly
            yearly_emission = prediction * 12


            # Yearly limit
            YEARLY_LIMIT = 2000


            # Determine status
            if yearly_emission >= YEARLY_LIMIT:

                signal = "🔴 YEARLY LIMIT REACHED"

                signal_color = "#dc3545"


            elif yearly_emission >= YEARLY_LIMIT * 0.80:

                signal = "🟡 NEAR YEARLY LIMIT"

                signal_color = "#ffc107"


            else:

                signal = "🟢 BELOW YEARLY LIMIT"

                signal_color = "#198754"


            # Send result to HTML
            return render(
                request,
                "individual.html",
                {
                    "monthly_emission": f"{prediction:.2f}",

                    "yearly_emission": f"{yearly_emission:.2f}",

                    "signal": signal,

                    "signal_color": signal_color
                }
            )


        except (ValueError, TypeError):

            return render(
                request,
                "individual.html",
                {
                    "error": "Please enter numbers only."
                }
            )


    # GET request
    return render(
        request,
        "individual.html"
    )