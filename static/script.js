
const API_URL = "http://127.0.0.1:8000";

let emailChart = null;
let threatChart = null;


// ==========================================
// 1. INITIALIZE CHARTS
// ==========================================

function initializeCharts() {

    if (typeof Chart === "undefined") {
        console.error("Chart.js library not loaded");
        return;
    }

    Chart.defaults.color = "#8492aa";
    Chart.defaults.font.family = "Inter";

    const emailCanvas = document.getElementById("emailChart");
    const threatCanvas = document.getElementById("threatChart");

    if (!emailCanvas || !threatCanvas) {
        console.error("Chart canvas elements not found");
        return;
    }

    // Email Intelligence Line Chart
    emailChart = new Chart(emailCanvas, {
        type: "line",

        data: {
            labels: ["Important", "Personal", "Promotions", "Spam"],

            datasets: [{
                label: "Emails",
                data: [0, 0, 0, 0],

                borderColor: "#9875ff",
                backgroundColor: "rgba(152,117,255,0.13)",

                fill: true,
                tension: 0.45,
                borderWidth: 3,

                pointRadius: 5,
                pointHoverRadius: 8,
                pointBackgroundColor: "#9875ff"
            }]
        },

        options: {
            responsive: true,
            maintainAspectRatio: false,

            animation: {
                duration: 1000,
                easing: "easeOutQuart"
            },

            plugins: {
                legend: {
                    display: false
                }
            },

            scales: {
                x: {
                    grid: {
                        display: false
                    }
                },

                y: {
                    beginAtZero: true,

                    ticks: {
                        precision: 0
                    },

                    grid: {
                        color: "#26334a"
                    }
                }
            }
        }
    });


    // Circular Threat Protection Chart
    threatChart = new Chart(threatCanvas, {
        type: "doughnut",

        data: {
            labels: ["Safe", "Risky"],

            datasets: [{
                data: [1, 0],

                backgroundColor: [
                    "#32d6a0",
                    "#ff647c"
                ],

                borderWidth: 0,
                hoverOffset: 8
            }]
        },

        options: {
            responsive: true,
            maintainAspectRatio: false,

            cutout: "78%",

            animation: {
                animateRotate: true,
                duration: 1200
            },

            plugins: {
                legend: {
                    display: false
                }
            }
        }
    });
}


// ==========================================
// 2. UPDATE CHARTS WITH DATABASE DATA
// ==========================================

function updateCharts(emails) {

    if (!emailChart || !threatChart) return;

    const count = category =>
        emails.filter(
            email => email.category === category
        ).length;


    const risky = emails.filter(email =>
        Number(email.risk_score || 0) >= 20
    ).length;

    const safe = emails.length - risky;


    // Update line chart
    emailChart.data.datasets[0].data = [
        count("Important"),
        count("Personal"),
        count("Promotions"),
        count("Spam")
    ];

    emailChart.update();


    // Update circular chart
    threatChart.data.datasets[0].data = [
        safe,
        risky
    ];

    threatChart.update();


    // Update security statistics
    document.getElementById("safeEmails").textContent = safe;

    document.getElementById("riskyEmails").textContent = risky;


    const percentage = emails.length
        ? Math.round((risky / emails.length) * 100)
        : 0;

    document.getElementById("threatPercentage").textContent =
        percentage + "%";
}


// ==========================================
// 3. SAFE TABLE CELL CREATION
// ==========================================

function createCell(value) {

    const cell = document.createElement("td");

    cell.textContent = value ?? "N/A";

    return cell;
}


// ==========================================
// 4. LOAD EMAILS FROM FASTAPI
// ==========================================

async function loadEmails() {

    try {

        const response = await fetch(`${API_URL}/emails`);

        if (!response.ok) {
            throw new Error("Could not fetch emails");
        }

        const emails = await response.json();

        updateDashboard(emails);

        displayEmails(emails);

    } catch (error) {

        console.error("Dashboard Error:", error);

    }
}


// ==========================================
// 5. UPDATE DASHBOARD STATISTICS
// ==========================================

function updateDashboard(emails) {

    const total = emails.length;

    const important = emails.filter(
        email => email.category === "Important"
    ).length;

    const promotions = emails.filter(
        email => email.category === "Promotions"
    ).length;

    const spam = emails.filter(
        email => email.category === "Spam"
    ).length;

    const phishing = emails.filter(
        email => Number(email.risk_score || 0) >= 20
    ).length;

    const highRisk = emails.filter(
        email => String(email.risk_level || "").toLowerCase() === "high"
    ).length;


    document.getElementById("totalEmails").textContent = total;

    document.getElementById("importantEmails").textContent = important;

    document.getElementById("promotionEmails").textContent = promotions;

    document.getElementById("spamEmails").textContent = spam;

    document.getElementById("phishingEmails").textContent = phishing;

    document.getElementById("highRiskEmails").textContent = highRisk;

    document.getElementById("importantEmailsMini").textContent = important;

    document.getElementById("personalEmailsMini").textContent =
        emails.filter(email => email.category === "Personal").length;

    document.getElementById("promotionsMini").textContent = promotions;

    document.getElementById("spamEmailsMini").textContent = spam;


    // Refresh charts whenever database data changes
    updateCharts(emails);
}


// ==========================================
// 6. DISPLAY EMAIL TABLE
// ==========================================

function displayEmails(emails) {

    const emailList = document.getElementById("emailList");

    emailList.replaceChildren();


    if (!emails.length) {

        const row = document.createElement("tr");

        const cell = createCell(
            "No analyzed emails yet. Analyze your first email above."
        );

        cell.colSpan = 5;

        cell.className = "empty-state";

        row.appendChild(cell);

        emailList.appendChild(row);

        return;
    }


    emails.slice().reverse().forEach(email => {

        const row = document.createElement("tr");

        row.appendChild(createCell(email.sender));

        row.appendChild(createCell(email.subject));

        row.appendChild(createCell(email.category));

        row.appendChild(createCell(email.risk_level));

        row.appendChild(createCell(email.received_date));

        emailList.appendChild(row);

    });
}


// ==========================================
// 7. ANALYZE EMAIL
// ==========================================

async function analyzeEmail() {

    const sender = document.getElementById("sender").value.trim();

    const subject = document.getElementById("subject").value.trim();

    const body = document.getElementById("body").value.trim();

    const resultBox = document.getElementById("result");


    if (!subject || !body) {

        resultBox.textContent =
            "Please enter the subject and email content.";

        return;
    }


    resultBox.textContent = "Analyzing email... Please wait.";


    try {

        const response = await fetch(`${API_URL}/analyze`, {

            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify({

                sender: sender || "Unknown",

                subject: subject,

                body: body,

                date: new Date().toISOString()

            })

        });


        const data = await response.json();


        if (!response.ok) {

            throw new Error(
                data.detail || "Email analysis failed"
            );

        }


        showAnalysisResult(data);


        // Refresh dashboard after analysis
        await loadEmails();


        document.getElementById("analyzeForm").reset();


    } catch (error) {

        console.error("Analysis Error:", error);

        resultBox.textContent = `Error: ${error.message}`;

    }
}


// ==========================================
// 8. DISPLAY ANALYSIS RESULT
// ==========================================

function showAnalysisResult(data) {

    const resultBox = document.getElementById("result");

    const phishing = data.phishing_analysis || {};


    const score = phishing.score ?? phishing.risk_score ?? 0;

    const level = phishing.level ?? phishing.risk_level ?? "Unknown";

    const reasons = phishing.reasons ?? [];


    resultBox.replaceChildren();


    const heading = document.createElement("h3");

    heading.textContent = "Analysis Completed";

    resultBox.appendChild(heading);


    const details = [

        `Category: ${data.category || "Unknown"}`,

        `Phishing Risk Score: ${score}/100`,

        `Risk Level: ${level}`

    ];


    details.forEach(detail => {

        const paragraph = document.createElement("p");

        paragraph.textContent = detail;

        resultBox.appendChild(paragraph);

    });


    if (Array.isArray(reasons) && reasons.length) {

        const reasonHeading = document.createElement("p");

        reasonHeading.textContent = "Detection Reasons:";

        resultBox.appendChild(reasonHeading);


        const list = document.createElement("ul");


        reasons.forEach(reason => {

            const item = document.createElement("li");

            item.textContent = reason;

            list.appendChild(item);

        });


        resultBox.appendChild(list);

    }

}


// ==========================================
// 9. INITIALIZE DASHBOARD
// ==========================================

document.addEventListener("DOMContentLoaded", () => {

    initializeCharts();

    loadEmails();

});
