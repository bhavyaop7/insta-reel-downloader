function downloadReel() {
  const url = document.getElementById("reelUrl").value;

  if (!url.includes("instagram.com/reel/")) {
    alert("Please paste a valid Instagram Reel URL.");
    return;
  }

  fetch("http://localhost:5000/api/download", {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
    },
    body: JSON.stringify({ reelUrl: url }),
  })
    .then(res => res.json())
    .then(data => {
      if (data.success) {
        document.getElementById("result").innerHTML =
          `<video src="${data.videoUrl}" controls width="100%"></video>
           <a href="${data.videoUrl}" download><button>Download in 1080p</button></a>`;
      } else {
        document.getElementById("result").innerText = "Error: " + data.message;
      }
    })
    .catch(err => {
      document.getElementById("result").innerText = "Server error.";
    });
}
