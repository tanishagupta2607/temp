let currentBill = "B1";

function selectBill(billId) {
    currentBill = billId;
    document.getElementById("currentBill").innerText =
        "Current Bill: " + billId;
    loadBills();
}

function addItem() {
    const itemId = document.getElementById("itemId").value;
    const quantity = document.getElementById("quantity").value;

    fetch("/billing/add", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        credentials: "same-origin",
        body: JSON.stringify({
            bill_id: currentBill,
            item_id: itemId,
            quantity: parseInt(quantity)
        })
    })
    .then(res => res.json())
    .then(data => {
        console.log(data);
        loadBills();
    })
    .catch(err => console.error(err));
}

function loadBills() {
    fetch("/bills")
    .then(res => res.json())
    .then(data => {
        const billData = data[currentBill] || { items: [] };
        document.getElementById("billOutput").innerText =
            JSON.stringify(billData, null, 2);
    });
}

window.onload = loadBills;