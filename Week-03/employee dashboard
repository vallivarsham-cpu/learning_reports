const API_URL = "http://127.0.0.1:8000";

export async function getEmployees() {
    const response = await fetch(`${API_URL}/employees/`);

    if (!response.ok) {
        throw new Error("Unable to fetch employees");
    }

    return response.json();
}

export async function addEmployee(employee: object) {
    const response = await fetch(`${API_URL}/employees/`, {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify(employee)
    });

    if (!response.ok) {
        throw new Error("Unable to add employee");
    }

    return response.json();
}

export async function updateEmployee(
    id: number,
    employee: object
) {
    const response = await fetch(`${API_URL}/employees/${id}`, {
        method: "PUT",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify(employee)
    });

    if (!response.ok) {
        throw new Error("Unable to update employee");
    }

    return response.json();
}

export async function deactivateEmployee(id: number) {
    const response = await fetch(
        `${API_URL}/employees/${id}/deactivate`,
        {
            method: "PATCH"
        }
    );

    if (!response.ok) {
        throw new Error("Unable to deactivate employee");
    }

    return response.json();
}
