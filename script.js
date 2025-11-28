const API = "http://127.0.0.1:8000";

function addEmployee() {
    fetch(API + "/add-employee", {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify({
            id: document.getElementById("empId").value,
            name: document.getElementById("empName").value
        })
    })
    .then(res => res.json())
    .then(data => alert(JSON.stringify(data)));
}

function markAttendance() {
    fetch(API + "/mark-attendance", {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify({
            employee_id: document.getElementById("attId").value,
            status: document.getElementById("attStatus").value
        })
    })
    .then(res => res.json())
    .then(data => alert("Block Hash: " + data.block_hash));
}

function loadChain() {
    fetch(API + "/get-chain")
    .then(res => res.json())
    .then(data => {
        document.getElementById("chainOutput").innerText =
            JSON.stringify(data, null, 4);
    });
}
