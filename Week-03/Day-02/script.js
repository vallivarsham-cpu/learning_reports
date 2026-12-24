const employees = [
    {
        id: 101,
        name: "Arun",
        email: "arun@gmail.com",
        department: "IT",
        salary: 25000
    },
    {
        id: 102,
        name: "Priya",
        email: "priya@gmail.com",
        department: "HR",
        salary: 30000
    },
    {
        id: 103,
        name: "Kumar",
        email: "kumar@gmail.com",
        department: "Finance",
        salary: 28000
    },
    {
        id: 104,
        name: "Divya",
        email: "divya@gmail.com",
        department: "Marketing",
        salary: 35000
    }
];


function displayEmployees(employeeList) {

    const table = document.getElementById("employeeTable");

    table.innerHTML = "";

    employeeList.forEach(function(employee) {

        const row = document.createElement("tr");

        [
            employee.id,
            employee.name,
            employee.email,
            employee.department,
            "₹" + employee.salary
        ].forEach(function(value) {

            const cell = document.createElement("td");

            cell.textContent = value;
            cell.className = "border p-3 text-center";

            row.appendChild(cell);

        });

        table.appendChild(row);

    });

    document.getElementById("message").textContent =
        employeeList.length + " employee(s) found.";
}


function searchEmployees() {

    const searchValue = document
        .getElementById("searchInput")
        .value.toLowerCase();

    const filteredEmployees = employees.filter(function(employee) {

        return employee.name.toLowerCase().includes(searchValue) ||
               employee.department.toLowerCase().includes(searchValue);

    });

    displayEmployees(filteredEmployees);


document
    .getElementById("searchInput")
    .addEventListener("input", searchEmployees);
displayEmployees(employees);
