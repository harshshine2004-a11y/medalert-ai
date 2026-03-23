document.addEventListener("DOMContentLoaded", function () {

    let table = document.getElementById("dataTable");
    let labels = [];
    let values = [];

    // Table se data read karo
    for (let i = 1; i < table.rows.length; i++) {

        let test = table.rows[i].cells[1].innerText;
        let value = parseFloat(table.rows[i].cells[2].innerText);

        labels.push(test);
        values.push(value);
    }

    // Chart banaye
    const ctx = document.getElementById("myChart");

    new Chart(ctx, {
        type: 'bar',
        data: {
            labels: labels,
            datasets: [{
                label: 'Test Values',
                data: values,
                borderWidth: 1
            }]
        }
    });

});