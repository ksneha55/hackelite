async function generatePlan() {
    const area = document.getElementById("area").value;
    const grade = document.getElementById("grade").value;

    const response = await fetch("http://127.0.0.1:8000/generate-plan", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({
            project_type: "Residential",
            area_sqft: area,
            material_grade: grade,
            location: "Urban"
        })
    });

    const data = await response.json();
    document.getElementById("output").innerText =
        JSON.stringify(data, null, 2);
}
