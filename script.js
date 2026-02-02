async function executeBoost() {
    const status = document.getElementById('status');
    const link = document.getElementById('targetLink').value;
    const type = document.getElementById('serviceType').value;

    if(!link) return alert("أدخل الرابط!");

    status.innerHTML = ">> جاري التنفيذ...";
    const res = await fetch('/api/boost', {
        method: 'POST',
        headers: {'Content-Type': 'application/json'},
        body: JSON.stringify({type: type, link: link})
    });
    const data = await res.json();
    status.innerHTML = `>> ${data.msg}`;
    status.style.color = data.status === "success" ? "#0f0" : "#f00";
}
