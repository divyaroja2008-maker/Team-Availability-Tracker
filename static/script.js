
const memberList = document.getElementById("member-list");
const availableCount = document.getElementById("available-count");
const totalCount = document.getElementById("total-count");
const message = document.getElementById("message");

async function loadMembers() {
    memberList.textContent = "Loading team members...";

    try {
        const response = await fetch("/members");

        if (!response.ok) {
            throw new Error("Unable to load team members");
        }

        const members = await response.json();
        displayMembers(members);

    } catch (error) {
        memberList.textContent = "Failed to load team members.";
        message.textContent = error.message;
    }
}

function displayMembers(members) {
    memberList.replaceChildren();

    const available = members.filter(member => member.available).length;

    availableCount.textContent = available;
    totalCount.textContent = members.length;

    members.forEach(member => {
        const card = document.createElement("div");
        card.className = `member-card ${member.available ? "available" : "unavailable"}`;

        const name = document.createElement("h3");
        name.textContent = member.name;

        const role = document.createElement("p");
        role.textContent = member.role;

        const status = document.createElement("p");
        status.className = "status";
        status.textContent = member.available ? "Available" : "Unavailable";

        const button = document.createElement("button");
        button.textContent = member.available ? "Mark Unavailable" : "Mark Available";

        button.addEventListener("click", () => updateAvailability(member, button));

        card.append(name, role, status, button);
        memberList.appendChild(card);
    });
}

async function updateAvailability(member, button) {
    const previousValue = member.available;
    const newValue = !previousValue;

    button.disabled = true;
    message.textContent = "Updating availability...";

    try {
        const response = await fetch(`/members/${member.id}`, {
            method: "PATCH",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({ available: newValue })
        });

        if (!response.ok) {
            throw new Error("Server could not update availability");
        }

        await response.json();
        message.textContent = "Availability updated successfully!";
        await loadMembers();

    } catch (error) {
        member.available = previousValue;
        message.textContent = "Update failed. Please try again.";
        await loadMembers();

    } finally {
        button.disabled = false;
    }
}

loadMembers();
