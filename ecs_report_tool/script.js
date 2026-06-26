function createRow(project, index) {
    const tr = document.createElement("tr");

    const pathTd = document.createElement("td");
    pathTd.textContent = project.Project_Path || "";

    const objectsTd = document.createElement("td");
    objectsTd.textContent = project.Total_Objects || "";

    const sizeTd = document.createElement("td");
    sizeTd.textContent = project.Total_Size || "";

    const neededTd = document.createElement("td");
    const checkbox = document.createElement("input");
    checkbox.type = "checkbox";
    checkbox.dataset.index = index;
    checkbox.addEventListener("change", updateSummary);
    neededTd.appendChild(checkbox);

    const notesTd = document.createElement("td");
    const notesInput = document.createElement("input");
    notesInput.type = "text";
    notesInput.className = "notes-input";
    notesInput.placeholder = "Owner / notes";
    notesInput.dataset.index = index;
    notesTd.appendChild(notesInput);

    tr.appendChild(pathTd);
    tr.appendChild(objectsTd);
    tr.appendChild(sizeTd);
    tr.appendChild(neededTd);
    tr.appendChild(notesTd);

    return tr;
}

function renderTable() {
    const tbody = document.getElementById("projectTableBody");
    tbody.innerHTML = "";

    projectData.forEach((project, index) => {
        const row = createRow(project, index);
        tbody.appendChild(row);
    });

    updateSummary();
}

function filterTable() {
    const query = document.getElementById("searchInput").value.toLowerCase().trim();
    const rows = document.getElementById("projectTableBody").rows;

    for (let i = 0; i < rows.length; i++) {
        const projectPath = rows[i].cells[0].innerText.toLowerCase();

        if (query === "" || projectPath.includes(query)) {
            rows[i].classList.remove("hidden");
        } else {
            rows[i].classList.add("hidden");
        }
    }

    updateSummary();
}

function resetTable() {
    document.getElementById("searchInput").value = "";
    filterTable();
}

function updateSummary() {
    const rows = document.getElementById("projectTableBody").rows;
    let visible = 0;
    let stillNeeded = 0;

    for (let i = 0; i < rows.length; i++) {
        if (!rows[i].classList.contains("hidden")) {
            visible++;
        }

        const checkbox = rows[i].cells[3].querySelector("input");
        if (checkbox && checkbox.checked) {
            stillNeeded++;
        }
    }

    document.getElementById("visibleCount").textContent =
        `Showing ${visible} of ${rows.length} rows`;

    document.getElementById("reviewedCount").textContent =
        `Marked still needed: ${stillNeeded}`;
}

function csvEscape(value) {
    const text = String(value ?? "");
    return `"${text.replaceAll('"', '""')}"`;
}

function exportReview() {
    const rows = document.getElementById("projectTableBody").rows;
    const lines = [
        "Project_Path,Total_Objects,Total_Size,Still_Needed,Owner_Notes"
    ];

    for (let i = 0; i < rows.length; i++) {
        const cells = rows[i].cells;
        const checked = cells[3].querySelector("input").checked ? "Yes" : "No";
        const notes = cells[4].querySelector("input").value;

        lines.push([
            csvEscape(cells[0].innerText),
            csvEscape(cells[1].innerText),
            csvEscape(cells[2].innerText),
            csvEscape(checked),
            csvEscape(notes)
        ].join(","));
    }

    const blob = new Blob([lines.join("\n") + "\n"], { type: "text/csv" });
    const link = document.createElement("a");

    link.href = URL.createObjectURL(blob);
    link.download = "ecs_project_review_results.csv";
    link.click();

    URL.revokeObjectURL(link.href);
}

document.addEventListener("DOMContentLoaded", () => {
    renderTable();

    document.getElementById("searchButton").addEventListener("click", filterTable);
    document.getElementById("resetButton").addEventListener("click", resetTable);
    document.getElementById("exportButton").addEventListener("click", exportReview);

    document.getElementById("searchInput").addEventListener("keydown", (event) => {
        if (event.key === "Enter") {
            filterTable();
        }
    });
});
