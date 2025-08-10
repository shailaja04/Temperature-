document.getElementById("tempForm").addEventListener("submit", function(event) {
    event.preventDefault(); // Stop form from reloading page

    const temperature = document.getElementById("temperature").value;
    const conversion = document.getElementById("conversion").value;

    fetch("/convert", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({ temperature: temperature, conversion: conversion })
    })
    .then(response => response.json())
    .then(data => {
        document.getElementById("result").textContent = data.result;
    })
    .catch(error => {
        document.getElementById("result").textContent = "Error: " + error;
    });
});
