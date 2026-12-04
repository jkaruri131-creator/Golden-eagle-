
from flask import Flask, render_template_string, session

app = Flask(__name__)

app.secret_key = "DIAMINES_AGENCIES_SECRET_KEY"


@app.route('/membership')
def membership():

    # Get the logged-in member's username
    username = session.get('username', 'Member')

    # Complete HTML page inside Python
    html = """

<!DOCTYPE html>
<html lang="en">

<head>

<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">

<title>DIAMINES AGENCIES</title>

<style>

* {
    margin: 0;
    padding: 0;
    box-sizing: border-box;
}

body {
    font-family: 'Segoe UI', Arial, sans-serif;
    background: #f5f1e9;
    color: #173b2c;
    padding: 12px;
}

/* BRAND HEADER */

.brand {
    display: flex;
    align-items: center;
    justify-content: space-between;
    background: linear-gradient(120deg, #002c1c, #006039, #00351f);
    padding: 18px;
    border-radius: 14px;
    border-bottom: 4px solid #e9b83e;
    box-shadow: 0 5px 15px #0003;
    margin-bottom: 20px;
}

.brand-name {
    color: #f5cf63;
    font-size: 25px;
    font-weight: 900;
    letter-spacing: 1px;
}

.crown {
    font-size: 35px;
}

.profile {
    width: 48px;
    height: 48px;
    border: 2px solid #e9c35e;
    border-radius: 50%;
    display: flex;
    justify-content: center;
    align-items: center;
    font-size: 25px;
}

/* PERSONALIZED GREETING */

.greeting {
    background: linear-gradient(110deg, #004c39, #087c61, #dba75c);
    padding: 25px 15px;
    border-radius: 18px;
    text-align: center;
    color: white;
    margin-bottom: 20px;
    box-shadow: 0 5px 15px #0002;
    border: 2px solid #d6b45e;
}

#greetingText {
    font-size: clamp(20px, 5vw, 30px);
    font-weight: 800;
    margin-bottom: 15px;
    color: white;
}

#welcomeText {
    font-size: clamp(17px, 4vw, 25px);
    font-weight: 900;
    line-height: 1.5;
    color: #ffe18a;
}

.greeting-line {
    width: 75%;
    height: 2px;
    background: #eac45c;
    margin: 13px auto;
}

/* ACCOUNT CARDS */

.cards {
    display: grid;
    grid-template-columns: repeat(2, 1fr);
    gap: 15px;
    margin-bottom: 22px;
}

.deposit, .balance {
    padding: 22px 10px;
    text-align: center;
    border-radius: 18px;
    color: white;
    box-shadow: 0 5px 12px #0003;
    min-width: 0;
}

.deposit {
    background: linear-gradient(140deg, #00a83e, #003d27);
    border: 2px solid #e9c34e;
}

.balance {
    background: linear-gradient(140deg, #8700c9, #260044);
    border: 2px solid #e5a8ff;
}

.card-icon {
    font-size: 35px;
    margin-bottom: 8px;
}

.cards h3 {
    font-size: 13px;
    margin-bottom: 9px;
}

.cards p {
    color: #ffdf64;
    font-size: 27px;
    font-weight: 900;
}

/* WALLET BUTTONS */

.wallet {
    display: grid;
    grid-template-columns: repeat(2, 1fr);
    gap: 13px;
    margin-bottom: 28px;
}

.walletfunds, .depositfunds {
    padding: 19px 8px;
    border: none;
    border-radius: 40px;
    color: white;
    font-size: 13px;
    font-weight: 900;
    cursor: pointer;
    box-shadow: 0 5px 10px #0003;
    transition: 0.3s;
}

.walletfunds {
    background: linear-gradient(120deg, #00b83e, #00451f);
}

.depositfunds {
    background: linear-gradient(120deg, #ffbd23, #b66b00);
}

.walletfunds:hover,
.depositfunds:hover {
    transform: translateY(-4px);
    filter: brightness(1.1);
}

/* PACKAGE GRID */

.packages {
    display: grid;
    grid-template-columns: repeat(2, minmax(0, 1fr));
    gap: 14px;
}

/* PACKAGE DESIGN */

.package {
    border-radius: 19px;
    overflow: hidden;
    text-align: center;
    box-shadow: 0 6px 15px #0003;
    border: 2px solid white;
    transition: 0.3s;
    min-width: 0;
}

.package:hover {
    transform: translateY(-5px);
    box-shadow: 0 10px 20px #0004;
}

/* ANIMAL SECTION */

.animal {
    padding: 18px 5px 10px;
    font-size: 75px;
    min-height: 120px;
    display: flex;
    justify-content: center;
    align-items: center;
}

/* PACKAGE DETAILS */

.package-info {
    padding: 13px 9px 15px;
    color: white;
}

.package h2 {
    font-size: 16px;
    line-height: 1.5;
    margin-bottom: 12px;
}

.price {
    color: #ffdf45;
    font-size: 17px;
    font-weight: 900;
    margin-bottom: 13px;
}

.opportunity-title {
    background: #ffd34e;
    color: #291800;
    border-radius: 30px;
    padding: 8px 4px;
    font-size: 11px;
    font-weight: 900;
    margin-bottom: 12px;
}

.services div {
    background: #ffffff18;
    border-radius: 7px;
    margin: 7px 0;
    padding: 8px 5px;
    text-align: left;
    font-size: 11px;
    line-height: 1.4;
}

/* ACTIVATION BUTTONS */

.package button {
    width: 100%;
    margin-top: 15px;
    padding: 13px 4px;
    border: 2px solid #ffe078;
    border-radius: 30px;
    background: linear-gradient(120deg, #ffe05a, #e99a00);
    color: #211500;
    font-size: 12px;
    font-weight: 900;
    cursor: pointer;
    transition: 0.3s;
}

.package button:hover {
    transform: scale(1.04);
    background: #fff0a5;
}

/* LION THEME */

.lion {
    background: #7d4800;
}

.lion .animal {
    background: linear-gradient(135deg, #ffcf37, #b76a00);
}

.lion .package-info {
    background: linear-gradient(145deg, #693700, #2c1800);
}

/* TIGER THEME */

.tiger {
    background: #a42b00;
}

.tiger .animal {
    background: linear-gradient(135deg, #ff792e, #b92700);
}

.tiger .package-info {
    background: linear-gradient(145deg, #842400, #3a1000);
}

/* CHEETER THEME */

.cheeter {
    background: #006caa;
}

.cheeter .animal {
    background: linear-gradient(135deg, #37b7f4, #07548d);
}

.cheeter .package-info {
    background: linear-gradient(145deg, #075b92, #052746);
}

/* ELEPHANT THEME */

.elephant {
    background: #6800a6;
}

.elephant .animal {
    background: linear-gradient(135deg, #a73be0, #450078);
}

.elephant .package-info {
    background: linear-gradient(145deg, #59008d, #210039);
}

/* FOOTER */

.footer {
    margin-top: 25px;
    padding: 20px 10px;
    background: linear-gradient(120deg, #002d1c, #00613c);
    border-top: 3px solid #e6ba4a;
    border-bottom: 3px solid #e6ba4a;
    border-radius: 12px;
    text-align: center;
    color: #ffda69;
    font-size: 19px;
    font-weight: bold;
    font-style: italic;
}

/* MOBILE RESPONSIVENESS */

@media (max-width: 380px) {

    .packages {
        grid-template-columns: 1fr;
    }

    .brand-name {
        font-size: 19px;
    }

    .animal {
        font-size: 85px;
    }
}

</style>

</head>

<body>

<!-- BRAND HEADER -->

<div class="brand">

    <div style="display:flex; align-items:center; gap:10px;">

        <span class="crown">👑</span>

        <div class="brand-name">
            DIAMINES<br>AGENCIES
        </div>

    </div>

    <div class="profile">👤</div>

</div>


<!-- PERSONALIZED GREETING -->

<div class="greeting">

    <h2 id="greetingText">
        GOOD MORNING, MEMBER 😊
    </h2>

    <div class="greeting-line"></div>

    <h1 id="welcomeText">
        WELCOME MEMBER TO DIAMINES AGENCIES
    </h1>

</div>


<!-- ACCOUNT CARDS -->

<div class="cards">

    <div class="deposit">

        <div class="card-icon">💰</div>

        <h3>TOTAL DEPOSIT</h3>

        <p>0.00</p>

    </div>


    <div class="balance">

        <div class="card-icon">👛</div>

        <h3>ACCOUNT BALANCE</h3>

        <p>0.00</p>

    </div>

</div>


<!-- WALLET BUTTONS -->

<div class="wallet">

    <button class="walletfunds">
        👛 USE WALLET FUNDS
    </button>

    <button class="depositfunds">
        💳 DEPOSIT
    </button>

</div>


<!-- PACKAGES -->

<div class="packages">


    <!-- LION PACKAGE -->

    <div class="package lion">

        <div class="animal">🦁</div>

        <div class="package-info">

            <h2>LION PACKAGE</h2>

            <div class="price">
                KSH. 1000
            </div>

            <div class="opportunity-title">
                OPPORTUNITIES OFFERED
            </div>

            <div class="services">

                <div>✅ DIGITAL MARKETING</div>

                <div>✅ ONLINE GAMING</div>

                <div>✅ AFFILIATE MARKETING</div>

                <div>✅ SIMPLE WRITINGS</div>

            </div>

            <button class="lionbutton">
                ACTIVATE LION
            </button>

        </div>

    </div>


    <!-- TIGER PACKAGE -->

    <div class="package tiger">

        <div class="animal">🐯</div>

        <div class="package-info">

            <h2>TIGER PACKAGE</h2>

            <div class="price">
                KSH. 2500
            </div>

            <div class="opportunity-title">
                OPPORTUNITIES OFFERED
            </div>

            <div class="services">

                <div>✅ DIGITAL MARKETING</div>

                <div>✅ ONLINE GAMING</div>

                <div>✅ AFFILIATE MARKETING</div>

                <div>✅ SIMPLE WRITINGS</div>

                <div>✅ EDITING JOBS</div>

            </div>

            <button class="tigerbutton">
                ACTIVATE TIGER
            </button>

        </div>

    </div>


    <!-- CHEETER PACKAGE -->

    <div class="package cheeter">

        <div class="animal">🐆</div>

        <div class="package-info">

            <h2>CHEETER PACKAGE</h2>

            <div class="price">
                KSH. 3500
            </div>

            <div class="opportunity-title">
                OPPORTUNITIES OFFERED
            </div>

            <div class="services">

                <div>✅ DIGITAL MARKETING</div>

                <div>✅ ONLINE GAMING</div>

                <div>✅ AFFILIATE MARKETING</div>

                <div>✅ SIMPLE WRITINGS</div>

                <div>✅ EDITING JOBS</div>

                <div>✅ TRANSLATION GIGS</div>

            </div>

            <button class="cheeterbutton">
                ACTIVATE CHEETER
            </button>

        </div>

    </div>


    <!-- ELEPHANT PACKAGE -->

    <div class="package elephant">

        <div class="animal">🐘</div>

        <div class="package-info">

            <h2>ELEPHANT PACKAGE</h2>

            <div class="price">
                KSH. 5500
            </div>

            <div class="opportunity-title">
                OPPORTUNITIES OFFERED
            </div>

            <div class="services">

                <div>✅ DIGITAL MARKETING</div>

                <div>✅ ONLINE GAMING</div>

                <div>✅ AFFILIATE MARKETING</div>

                <div>✅ SIMPLE WRITINGS</div>

                <div>✅ EDITING JOBS</div>

                <div>✅ TRANSLATION GIGS</div>

                <div>✅ TRANSCRIPTION WRITINGS</div>

            </div>

            <button class="elephantbutton">
                ACTIVATE ELEPHANT
            </button>

        </div>

    </div>

</div>


<!-- FOOTER -->

<div class="footer">

    Grow • Earn • Achieve More 👑

</div>


<!-- PERSONALIZED GREETING JAVASCRIPT -->

<script>

// Receive username from Python
const username = {{ username | tojson }};

// Get current hour
const currentHour = new Date().getHours();

// Determine greeting
let greeting;

if (currentHour >= 5 && currentHour < 12) {

    greeting = "GOOD MORNING";

}
else if (currentHour >= 12 && currentHour < 17) {

    greeting = "GOOD AFTERNOON";

}
else {

    greeting = "GOOD EVENING";

}

// Display personalized greeting
document.getElementById("greetingText").textContent =
    greeting + ", " + username + " 😊";

// Display personalized welcome
document.getElementById("welcomeText").textContent =
    "WELCOME " + username + " TO DIAMINES AGENCIES";

</script>

</body>
</html>

"""

    # Render HTML and send username
    return render_template_string(
        html,
        username=username
    )


# Run Flask application
if __name__ == '__main__':

    app.run(
        debug=True,
        host='0.0.0.0',
        port=5000
    )
