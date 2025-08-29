async function updateClock() {
    try {
        const time = await eel.get_time()();  // Call Python function
        document.getElementById('clock').innerText = time;
    } catch (err) {
        document.getElementById('clock').innerText = "Error";
        console.error("Eel error:", err);
    }
}

// Wait a little to ensure Eel server is ready
setTimeout(() => {
    updateClock();
    setInterval(updateClock, 1000);
}, 500);
