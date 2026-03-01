const socket = io();

// =======================
// CREATE CHART
// =======================
const ctx = document.getElementById("liveChart").getContext("2d");

const liveChart = new Chart(ctx, {
    type: "line",
    data: {
        labels: [],
        datasets: [
            {
                label: "Voltage (V)",
                data: [],
                borderColor: "#06b6d4",
                backgroundColor: "rgba(6,182,212,0.1)",
                tension: 0.3,
                fill: true
            }
        ]
    },
    options: {
        responsive: true,
        maintainAspectRatio: false,
        scales: {
            x: {
                display: false
            },
            y: {
                beginAtZero: false
            }
        }
    }
});

// =======================
// SOCKET UPDATE
// =======================
socket.on("update_data", function (data) {

    // Update voltage text
    document.getElementById("voltage").innerText =
        data.sensor.voltage + " V";

    // Update motor values
    for (let i = 0; i < 3; i++) {

        document.getElementById("m" + (i + 1)).innerText =
            data.sensor["m" + (i + 1)];

        let status = document.getElementById("status" + i);

        if (data.motors[i]) {
            status.innerText = "ON";
            status.className = "on";
        } else {
            status.innerText = "OFF";
            status.className = "off";
        }
    }

    // =======================
    // UPDATE CHART
    // =======================

    liveChart.data.labels.push("");
    liveChart.data.datasets[0].data.push(data.sensor.voltage);

    if (liveChart.data.labels.length > 20) {
        liveChart.data.labels.shift();
        liveChart.data.datasets[0].data.shift();
    }

    liveChart.update();

    // =======================
    // UPDATE ALARMS
    // =======================

    const alarmList = document.getElementById("alarmList");
    alarmList.innerHTML = "";

    data.alarms.forEach(alarm => {
        const li = document.createElement("li");
        li.innerText = alarm.time + " - " + alarm.message;
        alarmList.appendChild(li);
    });
});

// =======================
// TOGGLE MOTOR
// =======================
function toggle(motor) {
    socket.emit("toggle_motor", { motor: motor });
}