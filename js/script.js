const profileForm = document.getElementById("profileForm");
const nameInput = document.getElementById("name");
const bioInput = document.getElementById("bio");
const imageUrlInput = document.getElementById("imageUrl");
const bioCounter = document.getElementById("bioCounter");
const message = document.getElementById("message");
const submitButton = document.getElementById("submitButton");

const emptyState = document.getElementById("emptyState");
const profileCard = document.getElementById("profileCard");
const profileImage = document.getElementById("profileImage");
const profileName = document.getElementById("profileName");
const profileBio = document.getElementById("profileBio");

bioInput.addEventListener("input", () => {
    bioCounter.textContent = `${bioInput.value.length} / 300`;
});

function showMessage(text, type) {
    message.textContent = text;
    message.className = `message ${type}`;
}

function displayProfile(profile) {
    // textContent displays user input as text, never as HTML.
    profileName.textContent = profile.name;
    profileBio.textContent = profile.bio;

    profileImage.alt = `${profile.name}'s profile picture`;
    profileImage.classList.remove("image-error");
    profileImage.onerror = () => {
        profileImage.removeAttribute("src");
        profileImage.classList.add("image-error");
        showMessage(
            "This link is not a direct image or the image is unavailable. Use the image's direct address, not a Google search URL.",
            "error"
        );
    };
    profileImage.src = profile.imageUrl;

    emptyState.hidden = true;
    profileCard.hidden = false;
}

profileForm.addEventListener("submit", async (event) => {
    event.preventDefault();

    showMessage("", "");
    submitButton.disabled = true;
    submitButton.textContent = "Generating...";

    const profileData = {
        name: nameInput.value,
        bio: bioInput.value,
        imageUrl: imageUrlInput.value
    };

    try {
        // Send form data to Flask as a JSON POST request.
        const response = await fetch("/profile", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify(profileData)
        });

        const result = await response.json();

        if (!response.ok) {
            showMessage(result.error || "Something went wrong. Please try again.", "error");
            return;
        }

        // Build the card using the data returned by the server.
        displayProfile(result);
        showMessage("Your profile card was created successfully!", "success");

    } catch (error) {
        showMessage("Cannot connect to the server. Make sure Flask is running.", "error");
    } finally {
        submitButton.disabled = false;
        submitButton.textContent = "Generate profile";
    }
});
